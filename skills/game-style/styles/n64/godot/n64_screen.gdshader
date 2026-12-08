// Put on the TextureRect that shows the low-resolution SubViewport.
// Order matches the console: dither and cut to 5 bits per channel at the low
// resolution, then scale up smoothly with a slight horizontal blur.
shader_type canvas_item;

uniform float levels : hint_range(2.0, 256.0) = 32.0; // 32 = 5 bits per channel
uniform float dither : hint_range(0.0, 1.0) = 0.5;    // full strength looks noisier than a TV did
uniform float softness : hint_range(0.0, 1.0) = 0.5;  // 0 = plain bilinear
uniform sampler2D screen : filter_nearest, repeat_disable;

// The RDP's "magic square" pattern.
const float MAGIC[16] = float[](
	0.0, 6.0, 1.0, 7.0,
	4.0, 2.0, 5.0, 3.0,
	3.0, 5.0, 2.0, 4.0,
	7.0, 1.0, 6.0, 0.0);

vec3 texel(ivec2 p, ivec2 size) {
	p = clamp(p, ivec2(0), size - 1);
	vec3 c = texelFetch(screen, p, 0).rgb * (levels - 1.0);
	float threshold = (MAGIC[(p.y & 3) * 4 + (p.x & 3)] + 0.5) / 8.0;
	return floor(c + mix(0.5, threshold, dither)) / (levels - 1.0);
}

vec3 blurred(ivec2 p, ivec2 size) {
	vec3 sides = texel(p - ivec2(1, 0), size) + texel(p + ivec2(1, 0), size);
	return mix(texel(p, size), texel(p, size) * 0.5 + sides * 0.25, softness);
}

void fragment() {
	ivec2 size = textureSize(screen, 0);
	vec2 p = UV * vec2(size) - 0.5;
	ivec2 i = ivec2(floor(p));
	vec2 f = fract(p);
	vec3 top = mix(blurred(i, size), blurred(i + ivec2(1, 0), size), f.x);
	vec3 bottom = mix(blurred(i + ivec2(0, 1), size), blurred(i + ivec2(1, 1), size), f.x);
	COLOR = vec4(mix(top, bottom, f.y), 1.0);
}
