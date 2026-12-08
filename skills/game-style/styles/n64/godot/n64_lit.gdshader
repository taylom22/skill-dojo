// Characters and movable props: per-vertex light from the scene, no shadows or specular.
// On hardware a vertex held a normal OR a colour, so vertex colour is off by default.
shader_type spatial;
render_mode vertex_lighting, diffuse_lambert, specular_disabled, shadows_disabled, cull_back;
#include "n64_common.gdshaderinc"

uniform sampler2D albedo_tex : hint_default_white, filter_nearest_mipmap, repeat_disable;
uniform vec4 tint : source_color = vec4(1.0);
uniform int wrap_x : hint_enum("Wrap", "Mirror", "Clamp") = 0;
uniform int wrap_y : hint_enum("Wrap", "Mirror", "Clamp") = 0;
uniform int max_mip : hint_range(0, 6) = 0;
uniform float alpha_cutoff : hint_range(0.0, 1.0) = 0.0;
uniform bool use_vertex_color = false;
uniform bool vertex_color_is_linear = true;
uniform bool chrome = false; // fake reflection: UVs come from the view-space normal

varying vec3 shade;

void vertex() {
	shade = vec3(1.0);
	if (use_vertex_color) {
		shade = vertex_color_is_linear ? n64_to_srgb(COLOR.rgb) : COLOR.rgb;
	}
	if (chrome) {
		vec3 n = normalize((MODELVIEW_MATRIX * vec4(NORMAL, 0.0)).xyz);
		UV = n.xy * vec2(0.5, -0.5) + 0.5;
	}
}

void fragment() {
	vec4 t = n64_sample(albedo_tex, UV, dFdx(UV), dFdy(UV), max_mip, ivec2(wrap_x, wrap_y));
	if (t.a < alpha_cutoff) {
		discard;
	}
	vec3 c = t.rgb * shade * n64_uniform_color(tint.rgb, OUTPUT_IS_SRGB);
	ALBEDO = n64_output(c, OUTPUT_IS_SRGB);
	ROUGHNESS = 1.0;
}
