extends CharacterBody2D

@export_range(100.0, 800.0, 10.0) var speed := 360.0


func _physics_process(_delta: float) -> void:
	var direction := Input.get_vector("move_left", "move_right", "move_up", "move_down")
	velocity = direction * speed
	move_and_slide()
	global_position = global_position.clamp(
		Vector2(24.0, 112.0),
		get_viewport_rect().size - Vector2(24.0, 24.0)
	)
	if not direction.is_zero_approx():
		rotation = direction.angle() + PI / 2.0


func _draw() -> void:
	var ship := PackedVector2Array([
		Vector2(0.0, -22.0),
		Vector2(15.0, 17.0),
		Vector2(0.0, 11.0),
		Vector2(-15.0, 17.0),
	])
	draw_colored_polygon(ship, Color(0.36, 0.86, 1.0))
	draw_polyline(
		PackedVector2Array([ship[0], ship[1], ship[2], ship[3], ship[0]]),
		Color(0.88, 0.97, 1.0),
		2.0,
		true
	)
