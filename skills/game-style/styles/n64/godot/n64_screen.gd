extends TextureRect
## Shows a low-resolution SubViewport with the N64-style output filter.
## Put your 3D scene inside the SubViewport and draw modern UI above this node.

@export var viewport: SubViewport
## 4:3 is 320x240. For widescreen keep the height: 426x240.
@export var internal_size := Vector2i(320, 240)

func _ready() -> void:
	viewport.size = internal_size
	viewport.msaa_3d = Viewport.MSAA_4X # stands in for the console's edge anti-aliasing
	viewport.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	texture = viewport.get_texture()
	expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	(material as ShaderMaterial).set_shader_parameter("screen", texture)
