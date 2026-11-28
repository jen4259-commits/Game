extends Node2D

const PRESETS := [
	{
		"name": "Mobile",
		"filter": Viewport.DEFAULT_CANVAS_ITEM_TEXTURE_FILTER_NEAREST,
		"max_fps": 30,
	},
	{
		"name": "Performance",
		"filter": Viewport.DEFAULT_CANVAS_ITEM_TEXTURE_FILTER_LINEAR,
		"max_fps": 60,
	},
	{
		"name": "Cinematic",
		"filter": Viewport.DEFAULT_CANVAS_ITEM_TEXTURE_FILTER_LINEAR_WITH_MIPMAPS,
		"max_fps": 120,
	},
]

@onready var graphics_preset: OptionButton = %GraphicsPreset


func _ready() -> void:
	for preset in PRESETS:
		graphics_preset.add_item(preset.name)
	graphics_preset.item_selected.connect(_apply_graphics_preset)
	graphics_preset.select(1)
	_apply_graphics_preset(1)


func _apply_graphics_preset(index: int) -> void:
	var preset: Dictionary = PRESETS[index]
	get_viewport().canvas_item_default_texture_filter = preset.filter
	Engine.max_fps = preset.max_fps


func _draw() -> void:
	var viewport_size := get_viewport_rect().size
	for index in range(90):
		var star_position := Vector2(
			fposmod(float(index * 127 + 41), viewport_size.x),
			fposmod(float(index * 67 + 19), viewport_size.y)
		)
		var brightness := 0.35 + float(index % 5) * 0.12
		draw_circle(star_position, 1.0, Color(0.55, 0.75, 1.0, brightness))

	draw_circle(viewport_size * Vector2(0.78, 0.7), 160.0, Color(0.11, 0.17, 0.36, 0.12))
	draw_circle(viewport_size * Vector2(0.2, 0.85), 110.0, Color(0.27, 0.11, 0.35, 0.1))
