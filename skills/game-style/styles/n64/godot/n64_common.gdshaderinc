// Shared N64-style helpers for Godot 4. Written from the hardware behaviour
// described in ../rendering.md, not copied from another project.

const int N64_WRAP = 0;
const int N64_MIRROR = 1;
const int N64_CLAMP = 2;

int n64_address(int i, int size, int mode) {
	if (mode == N64_CLAMP) {
		return clamp(i, 0, size - 1);
	}
	if (mode == N64_MIRROR) {
		int period = size * 2;
		int m = ((i % period) + period) % period;
		return m < size ? m : period - 1 - m;
	}
	return ((i % size) + size) % size;
}

// Three-point filter: the texel square is cut along its diagonal and only the
// three corners of the half containing the sample are blended.
vec4 n64_sample_level(sampler2D tex, vec2 uv, int lod, ivec2 mode) {
	ivec2 size = textureSize(tex, lod);
	vec2 p = uv * vec2(size) - 0.5;
	ivec2 i = ivec2(floor(p));
	vec2 f = fract(p);
	int x0 = n64_address(i.x, size.x, mode.x);
	int x1 = n64_address(i.x + 1, size.x, mode.x);
	int y0 = n64_address(i.y, size.y, mode.y);
	int y1 = n64_address(i.y + 1, size.y, mode.y);
	vec4 right = texelFetch(tex, ivec2(x1, y0), lod);
	vec4 below = texelFetch(tex, ivec2(x0, y1), lod);
	if (f.x + f.y < 1.0) {
		vec4 base = texelFetch(tex, ivec2(x0, y0), lod);
		return base + f.x * (right - base) + f.y * (below - base);
	}
	vec4 far = texelFetch(tex, ivec2(x1, y1), lod);
	return far + (1.0 - f.x) * (below - far) + (1.0 - f.y) * (right - far);
}

// dx and dy are dFdx(uv) and dFdy(uv). max_mip 0 turns mipmaps off.
vec4 n64_sample(sampler2D tex, vec2 uv, vec2 dx, vec2 dy, int max_mip, ivec2 mode) {
	if (max_mip <= 0) {
		return n64_sample_level(tex, uv, 0, mode);
	}
	vec2 size = vec2(textureSize(tex, 0));
	float d = max(dot(dx * size, dx * size), dot(dy * size, dy * size));
	float lod = clamp(0.5 * log2(max(d, 1e-8)), 0.0, float(max_mip));
	int lo = int(floor(lod));
	int hi = min(lo + 1, max_mip);
	return mix(n64_sample_level(tex, uv, lo, mode),
			n64_sample_level(tex, uv, hi, mode), fract(lod));
}

vec3 n64_to_srgb(vec3 c) {
	c = clamp(c, 0.0, 1.0);
	return mix(1.055 * pow(c, vec3(1.0 / 2.4)) - 0.055, c * 12.92,
			vec3(lessThan(c, vec3(0.0031308))));
}

vec3 n64_to_linear(vec3 c) {
	c = clamp(c, 0.0, 1.0);
	return mix(pow((c + 0.055) / 1.055, vec3(2.4)), c / 12.92,
			vec3(lessThan(c, vec3(0.04045))));
}

// Renderers disagree on colour space: Compatibility works in display space,
// Forward+ and Mobile in linear. Pass OUTPUT_IS_SRGB to both helpers.
vec3 n64_output(vec3 display, bool output_is_srgb) {
	return output_is_srgb ? display : n64_to_linear(display);
}

vec3 n64_uniform_color(vec3 c, bool output_is_srgb) {
	return output_is_srgb ? c : n64_to_srgb(c);
}
