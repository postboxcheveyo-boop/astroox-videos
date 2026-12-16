// Schwarzschild ray tracer: for every pixel, trace the light ray backwards, record up to 3 crossings of a
// thin accretion disk (radius, azimuth, redshift factor g) and the final sky direction (or capture).
// Units: G = c = M = 1, horizon at r = 2. Orbit equation u'' = 3u^2 - u with u = 1/r.
// usage: bhmap W H r_obs elev_deg fov_deg yaw_deg pitch_deg roll_deg r_in r_out out.bin
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
typedef struct { double x, y, z; } v3;
static v3 add(v3 a, v3 b) { return (v3){a.x + b.x, a.y + b.y, a.z + b.z}; }
static v3 mul(v3 a, double s) { return (v3){a.x * s, a.y * s, a.z * s}; }
static double dot(v3 a, v3 b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
static v3 cross(v3 a, v3 b) { return (v3){a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x}; }
static v3 nrm(v3 a) { return mul(a, 1.0 / sqrt(dot(a, a))); }
static v3 rot(v3 v, v3 k, double a) {  // Rodrigues
    return add(add(mul(v, cos(a)), mul(cross(k, v), sin(a))), mul(k, dot(k, v) * (1 - cos(a))));
}
#define NP 11
int main(int argc, char **argv) {
    if (argc < 12) { fprintf(stderr, "args\n"); return 1; }
    int W = atoi(argv[1]), H = atoi(argv[2]);
    double ro = atof(argv[3]), el = atof(argv[4]) * M_PI / 180, fov = atof(argv[5]) * M_PI / 180;
    double yaw = atof(argv[6]) * M_PI / 180, pitch = atof(argv[7]) * M_PI / 180, roll = atof(argv[8]) * M_PI / 180;
    double rin = atof(argv[9]), rout = atof(argv[10]);
    float *out = malloc(sizeof(float) * (size_t)W * H * NP);
    v3 P = {0, -ro * cos(el), ro * sin(el)};
    v3 f = nrm(mul(P, -1)), up0 = {0, 0, 1};
    v3 rt = nrm(cross(f, up0)), up = cross(rt, f);
    f = rot(f, up, -yaw); rt = rot(rt, up, -yaw);
    f = rot(f, rt, pitch); up = rot(up, rt, pitch);
    rt = rot(rt, f, roll); up = rot(up, f, roll);
    double tf = tan(fov / 2), Eloc = 1.0 / sqrt(1 - 2.0 / ro);
    v3 e1 = nrm(P);
#pragma omp parallel for schedule(dynamic, 4)
    for (int j = 0; j < H; j++) {
        for (int i = 0; i < W; i++) {
            float *o = out + ((size_t)j * W + i) * NP;
            for (int k = 0; k < NP; k++) o[k] = 0;
            double xn = (2.0 * (i + 0.5) / W - 1) * tf, yn = (1 - 2.0 * (j + 0.5) / H) * tf * H / W;
            v3 d = nrm(add(f, add(mul(rt, xn), mul(up, yn))));
            double ca = dot(d, e1);
            v3 e2p = add(d, mul(e1, -ca));
            double sa = sqrt(dot(e2p, e2p));
            o[0] = -1;  // sky theta; -1 = captured
            if (sa < 1e-9) {
                if (ca > 0) { o[0] = acos(e1.z); o[1] = atan2(e1.y, e1.x); }
                continue;
            }
            v3 e2 = mul(e2p, 1 / sa);
            double Lz = -cross(P, d).z * Eloc;           // photon angular momentum about the disk axis (E = 1)
            double b = ro * sa / sqrt(1 - 2.0 / ro);
            double u = 1 / ro, w2 = 1 / (b * b) - u * u * (1 - 2 * u);
            double w = (ca > 0 ? -1 : 1) * sqrt(w2 > 0 ? w2 : 0);
            double phi = 0, zprev = ro * e1.z;  // z of position (cos phi e1 + sin phi e2) * r
            int hits = 0;
            while (phi < 8 * M_PI) {
                double h = u < 0.05 ? 0.02 : (u > 0.3 ? 0.002 : 0.005);
                // RK4 on (u, w)
                double k1u = w, k1w = 3 * u * u - u;
                double u2 = u + 0.5 * h * k1u, w2_ = w + 0.5 * h * k1w;
                double k2u = w2_, k2w = 3 * u2 * u2 - u2;
                double u3 = u + 0.5 * h * k2u, w3 = w + 0.5 * h * k2w;
                double k3u = w3, k3w = 3 * u3 * u3 - u3;
                double u4 = u + h * k3u, w4 = w + h * k3w;
                double k4u = w4, k4w = 3 * u4 * u4 - u4;
                double un = u + h / 6 * (k1u + 2 * k2u + 2 * k3u + k4u);
                double wn = w + h / 6 * (k1w + 2 * k2w + 2 * k3w + k4w);
                double phin = phi + h;
                if (un <= 0) {  // escaped to infinity: asymptotic direction is the radial direction at u = 0
                    double pinf = phi + h * u / (u - un);
                    v3 dir = add(mul(e1, cos(pinf)), mul(e2, sin(pinf)));
                    o[0] = acos(fmax(-1, fmin(1, dir.z))); o[1] = atan2(dir.y, dir.x);
                    break;
                }
                double zn = (cos(phin) * e1.z + sin(phin) * e2.z) / un;
                if (hits < 3 && ((zprev > 0) != (zn > 0))) {
                    double zc = (cos(phi) * e1.z + sin(phi) * e2.z), zcn = (cos(phin) * e1.z + sin(phin) * e2.z);
                    double fr = zc / (zc - zcn);                 // angular zero of the plane crossing
                    double pc = phi + fr * h, uc = u + fr * (un - u), rc = 1 / uc;
                    if (rc >= rin && rc <= rout) {
                        v3 X = mul(add(mul(e1, cos(pc)), mul(e2, sin(pc))), rc);
                        double Om = pow(rc, -1.5);
                        double g = Eloc * sqrt(1 - 3 / rc) / (1 - Om * Lz);
                        o[2 + 3 * hits] = rc; o[3 + 3 * hits] = atan2(X.y, X.x); o[4 + 3 * hits] = g;
                        hits++;
                    }
                }
                zprev = zn; u = un; w = wn; phi = phin;
                if (u >= 0.5) break;  // inside the horizon: captured
            }
        }
    }
    FILE *fo = fopen(argv[11], "wb");
    fwrite(out, sizeof(float), (size_t)W * H * NP, fo); fclose(fo);
    return 0;
}
