// Two textures blended by vertex alpha, then multiplied by vertex colour.
// Alpha 1 shows texture A, alpha 0 shows texture B.
shader_type spatial;
render_mode unshaded, cull_back;
#include "n64_common.gdshaderinc"

uniform sampler2D tex_a : hint_default_white, filter_nearest_mipmap, repeat_disable;
uniform sampler2D tex_b : hint_default_white, filter_nearest_mipmap, repeat_disable;
uniform vec2 uv_scale_a = vec2(1.0);
uniform vec2 uv_scale_b = vec2(1.0);
uniform int max_mip : hint_range(0, 6) = 0;
uniform bool vertex_color_is_linear = true;

varying vec4 shade;

void vertex() {
	shade = vec4(vertex_color_is_linear ? n64_to_srgb(COLOR.rgb) : COLOR.rgb, COLOR.a);
}

void fragment() {
	vec2 ua = UV * uv_scale_a;
	vec2 ub = UV * uv_scale_b;
	vec3 a = n64_sample(tex_a, ua, dFdx(ua), dFdy(ua), max_mip, ivec2(0)).rgb;
	vec3 b = n64_sample(tex_b, ub, dFdx(ub), dFdy(ub), max_mip, ivec2(0)).rgb;
	ALBEDO = n64_output(mix(b, a, shade.a) * shade.rgb, OUTPUT_IS_SRGB);
}
