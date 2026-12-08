// World geometry: texture x vertex colour, no real-time light. The default choice.
shader_type spatial;
render_mode unshaded, cull_back;
#include "n64_common.gdshaderinc"

// No source_color hint: the N64 multiplied display-space values, so this does too.
uniform sampler2D albedo_tex : hint_default_white, filter_nearest_mipmap, repeat_disable;
uniform vec4 tint : source_color = vec4(1.0);
uniform vec2 uv_scale = vec2(1.0);
uniform vec2 uv_scroll = vec2(0.0);
uniform int wrap_x : hint_enum("Wrap", "Mirror", "Clamp") = 0;
uniform int wrap_y : hint_enum("Wrap", "Mirror", "Clamp") = 0;
uniform int max_mip : hint_range(0, 6) = 0; // import with mipmaps before raising
uniform float alpha_cutoff : hint_range(0.0, 1.0) = 0.0; // 0.5 for cutouts
uniform bool vertex_color_is_linear = true; // true for glTF, false if painted as sRGB

varying vec3 shade;

void vertex() {
	shade = vertex_color_is_linear ? n64_to_srgb(COLOR.rgb) : COLOR.rgb;
	UV = UV * uv_scale + uv_scroll * TIME;
}

void fragment() {
	vec4 t = n64_sample(albedo_tex, UV, dFdx(UV), dFdy(UV), max_mip, ivec2(wrap_x, wrap_y));
	if (t.a < alpha_cutoff) {
		discard;
	}
	ALBEDO = n64_output(t.rgb * shade * n64_uniform_color(tint.rgb, OUTPUT_IS_SRGB), OUTPUT_IS_SRGB);
}
