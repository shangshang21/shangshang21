// D2Q9 BGK, lattice units. Row number increases upward.
// Usage: ./wake Re D output_prefix [nt] [save_fields] [height_in_D]
#include <algorithm>
#include <cmath>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using std::vector;
using F = float;
constexpr int ex[] = {0, 1, 0, -1, 0, 1, -1, -1, 1}, ey[] = {0, 0, 1, 0, -1, 1, 1, -1, -1};
constexpr int opp[] = {0, 3, 4, 1, 2, 7, 8, 5, 6};
constexpr F wt[] = {4.f / 9,  1.f / 9,  1.f / 9,  1.f / 9, 1.f / 9,
                    1.f / 36, 1.f / 36, 1.f / 36, 1.f / 36};
int main(int argc, char **argv) {
  if (argc < 4)
    return 1;
  const int re = std::stoi(argv[1]), D = std::stoi(argv[2]);
  if (re < 10 || re > 120 || D < 12 || D > 64 || D % 2)
    return 2;
  const int height = argc > 6 ? std::stoi(argv[6]) : 12;
  if (height < 10 || height > 32)
    return 2;
  const int W = D * 24, H = D * height, N = W * H, x0 = 5 * D, y0 = H / 2;
  const F U = .0625f, nu = U * D / re, om = 1 / (.5f + 3 * nu);
  const int tD = D * 16, steps = argc > 4 ? std::stoi(argv[4]) : 144 * tD;
  if (steps < 1 || steps > 10000000)
    return 2;
  const bool save = argc < 6 || std::stoi(argv[5]) != 0;
  std::string stem(argv[3]);
  std::ofstream log(stem + ".csv"), fields;
  if (save)
    fields.open(stem + ".bin", std::ios::binary);
  if (!log || (save && !fields))
    return 3;
  log << "step,tU_D,vy_U,rho_min,rho_max,mean_rho\n";
  log.precision(9);
  vector<F> a(9 * N), b(9 * N), ux(N), uy(N);
  vector<unsigned char> wall(N);
  struct Link {
    int i, k;
  };
  vector<Link> links;
  for (int i = 0; i < N; i++) {
    int x = i % W, y = i / W;
    wall[i] = (x - x0) * (x - x0) + (y - y0) * (y - y0) <= D * D / 4;
    F u = wall[i] ? 0 : U;
    // One small transverse velocity pulse at t=0 only, identical in dimensionless units.
    F v = wall[i] ? 0
                  : .018f * U *
                        std::exp(-((x - x0 - 2 * D) * (x - x0 - 2 * D) + (y - y0) * (y - y0)) /
                                 (1.f * D * D));
    for (int k = 0; k < 9; k++) {
      F q = ex[k] * u + ey[k] * v;
      a[k * N + i] = wt[k] * (1 + 3 * q + 4.5f * q * q - 1.5f * (u * u + v * v));
    }
  }
  for (int i = W; i < N - W; i++)
    if (wall[i])
      for (int k = 1; k <= 8; k++) {
        int j = i + ex[k] + ey[k] * W;
        if (!wall[j])
          links.push_back({i, k});
      }
  // Set post-collision values in the obstacle for halfway bounce-back.
  auto bounce = [&](vector<F> &f) {
    for (auto l : links)
      f[l.k * N + l.i] = f[opp[l.k] * N + l.i + ex[l.k] + ey[l.k] * W];
  };
  bounce(a);
  const int left = x0 - 2 * D, bottom = y0 - 3 * D, nx = 16 * D, ny = 6 * D;
  vector<float> curl(nx * ny);
  for (int t = 1; t <= steps; t++) {
    const bool sample = t % 16 == 0;
    const bool frame = save && t > steps - 12 * tD && t % (tD / 8) == 0;
    const bool stats = t % tD == 0;
    double mass = 0;
    float lo = 2, hi = 0;
    for (int y = 0; y < H; y++) {
      int j = y * W, jp = (y ? y - 1 : H - 1) * W, jm = (y == H - 1 ? 0 : y + 1) * W;
      // Pull streaming, transverse periodic boundaries. Inlet: Zou/He velocity.
      // Outlet: zero streamwise derivative on incoming populations.
      for (int x = 0; x < W; x++) {
        int i = j + x, l = x ? x - 1 : 0, r = x == W - 1 ? x : x + 1;
        if (wall[i]) {
          continue;
        } // Solid velocities remain zero. Only bounce() writes outgoing links.
        F f0 = a[i], f1 = a[N + j + l], f2 = a[2 * N + jp + x], f3 = a[3 * N + j + r],
          f4 = a[4 * N + jm + x], f5 = a[5 * N + jp + l], f6 = a[6 * N + jp + r],
          f7 = a[7 * N + jm + r], f8 = a[8 * N + jm + l];
        if (x == 0) {
          F ru = U * (f0 + f2 + f4 + 2 * (f3 + f6 + f7)) / (1 - U);
          f1 = f3 + 2 * ru / 3;
          f5 = f7 + .5f * (f4 - f2) + ru / 6;
          f8 = f6 + .5f * (f2 - f4) + ru / 6;
        }
        F rho = f0 + f1 + f2 + f3 + f4 + f5 + f6 + f7 + f8;
        F u = (f1 - f3 + f5 - f6 - f7 + f8) / rho, v = (f2 - f4 + f5 + f6 - f7 - f8) / rho;
        if (frame || sample) {
          ux[i] = u;
          uy[i] = v;
        }
        if (stats) {
          if (!std::isfinite(rho) || rho < .7f || rho > 1.3f) {
            std::cerr << "Density outside diagnostic bounds at step " << t << std::endl;
            return 6;
          }
          lo = std::min(lo, rho);
          hi = std::max(hi, rho);
          mass += rho;
        }
        F z = 1 - 1.5f * (u * u + v * v);
        auto relax = [&](int k, F f, F q) {
          b[k * N + i] = f + om * (rho * wt[k] * (z + q * (3 + 4.5f * q)) - f);
        };
        relax(0, f0, 0);
        relax(1, f1, u);
        relax(2, f2, v);
        relax(3, f3, -u);
        relax(4, f4, -v);
        relax(5, f5, u + v);
        relax(6, f6, v - u);
        relax(7, f7, -u - v);
        relax(8, f8, u - v);
      }
    }
    bounce(b);
    a.swap(b);
    if (sample) {
      float v = uy[y0 * W + x0 + 4 * D] / U;
      if (!std::isfinite(v) || std::abs(v) > 4)
        return 4;
      log << t << ',' << double(t) / tD << ',' << v << ',';
      if (stats)
        log << lo << ',' << hi << ',' << mass / std::count(wall.begin(), wall.end(), 0);
      else
        log << ",,";
      log << '\n';
    }
    if (frame) {
      for (int y = 0; y < ny; y++)
        for (int x = 0; x < nx; x++) {
          int i = (bottom + ny - 1 - y) * W + left + x;
          curl[y * nx + x] =
              wall[i] ? 0 : (uy[i + 1] - uy[i - 1] - ux[i + W] + ux[i - W]) * (.5f * D / U);
        }
      fields.write(reinterpret_cast<char *>(curl.data()), curl.size() * sizeof(float));
    }
    if (t % (12 * tD) == 0) {
      log.flush();
      std::cout << t / tD << " / " << steps / tD << std::endl;
    }
  }
  log.flush();
  if (save)
    fields.flush();
  return !log || (save && !fields) ? 5 : 0;
}
