// Orthographic surface raster for the v2025.05 nxsedit PLY export of HT 118.
// Build with g++ -O3 -std=c++17 project_surface.cpp -o project_surface.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

struct Vertex { float x, y, z; std::uint32_t rgba; };
static_assert(sizeof(Vertex) == 16);
constexpr int width = 1630;
constexpr int height = 2150;
constexpr float scale = 30.0f;

void rasterize(const Vertex& a, const Vertex& b, const Vertex& c, std::vector<float>& depth) {
    float det = (b.y - c.y) * (a.x - c.x) + (c.x - b.x) * (a.y - c.y);
    if (std::abs(det) < 1e-7f) return;
    int left = std::max(0, int(std::ceil(std::min({a.x, b.x, c.x}))));
    int right = std::min(width - 1, int(std::floor(std::max({a.x, b.x, c.x}))));
    int top = std::max(0, int(std::ceil(std::min({a.y, b.y, c.y}))));
    int bottom = std::min(height - 1, int(std::floor(std::max({a.y, b.y, c.y}))));
    for (int y = top; y <= bottom; ++y) {
        for (int x = left; x <= right; ++x) {
            float u = ((b.y-c.y)*(x-c.x) + (c.x-b.x)*(y-c.y))/det;
            float v = ((c.y-a.y)*(x-c.x) + (a.x-c.x)*(y-c.y))/det;
            float w = 1-u-v;
            if (u < 0 || v < 0 || w < 0) continue;
            float& sample = depth[y*width + x];
            sample = std::max(sample, u*a.z + v*b.z + w*c.z);
        }
    }
}

int main(int argc, char* argv[]) {
    if (argc != 3) { std::cerr << "Usage: project_surface mesh.ply depth.bin\n"; return 2; }
    std::ifstream input(argv[1], std::ios::binary);
    std::ofstream output(argv[2], std::ios::binary);
    if (!input || !output) throw std::runtime_error("Cannot open input or output");
    std::string header, line;
    while (std::getline(input, line)) {
        header += line + '\n';
        if (line == "end_header") break;
    }
    const std::string expected =
        "element vertex 4442325\nproperty float x\nproperty float y\nproperty float z\n"
        "property uchar red\nproperty uchar green\nproperty uchar blue\nproperty uchar alpha\n"
        "element face 8516788\nproperty list uchar int vertex_indices\nend_header\n";
    if (header.find("format binary_little_endian 1.0") == std::string::npos ||
        header.find(expected) == std::string::npos)
        throw std::runtime_error("Unexpected export format. See METHOD.md for the pinned input and exporter.");
    std::vector<Vertex> vertices(4442325);
    input.read(reinterpret_cast<char*>(vertices.data()), sizeof(Vertex) * vertices.size());
    for (Vertex& vertex : vertices) {
        vertex.x = (vertex.x + 27) * scale;
        vertex.y = (36 - vertex.y) * scale;
    }
    std::vector<float> depth(width*height, -100.0f);
    for (int face = 0; face < 8516788; ++face) {
        unsigned char count;
        std::array<std::uint32_t, 3> index;
        input.read(reinterpret_cast<char*>(&count), 1);
        input.read(reinterpret_cast<char*>(index.data()), sizeof(index));
        if (!input || count != 3) throw std::runtime_error("Invalid face");
        rasterize(vertices.at(index[0]), vertices.at(index[1]), vertices.at(index[2]), depth);
    }
    output.write(reinterpret_cast<const char*>(depth.data()), sizeof(float)*depth.size());
    if (!output) throw std::runtime_error("Depth write failed");
}
