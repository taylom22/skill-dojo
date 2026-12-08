extends Node
## Squash and stretch, hit stop and stepped playback for one character or object.
##
## Add as a child of the character and set `visual` to the node that holds the model or
## sprite, with its origin at the feet. This script owns that node's position and scale, so
## move the character's body, not the visual. Works with Node3D and Node2D visuals.
##
##   $MotionFeel.stretch(-0.3)             # on landing: 30% shorter, then springs back
##   $MotionFeel.stretch(0.25)             # on jumping: 25% taller, then springs back
##   $MotionFeel.hit_stop(0.08, Vector3.RIGHT * 0.1)  # on both attacker and target
##   if $MotionFeel.frozen: return         # first line of the character's _physics_process

@export var visual: Node
## Optional. When set, this script plays it, so that hit stop and step_fps can control it.
@export var animation: AnimationMixer
## How quickly the squash springs back, in swings per second.
@export var frequency := 5.0
## 1 settles with no overshoot, 0.45 overshoots by about 20%.
@export_range(0.05, 1.0) var damping := 0.45
## 0 plays smoothly. 12 holds each pose for five frames at 60 fps, like drawn animation.
@export var step_fps := 0.0
## Scales squash and shake. Connect it to a "reduce motion" option.
@export_range(0.0, 1.0) var intensity := 1.0

## Resting stretch. Set it every frame from falling speed, for example, or leave it at 0.
var target := 0.0
var frozen: bool:
	get: return _stop > 0.0

var _x := 0.0
var _v := 0.0
var _stop := 0.0
var _stop_length := 0.0
var _shake := Vector3.ZERO
var _debt := 0.0
var _base_scale: Variant
var _base_position: Variant


func _ready() -> void:
	_base_scale = visual.scale
	_base_position = visual.position
	if animation:
		animation.callback_mode_process = AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_MANUAL


func stretch(amount: float) -> void:
	_x = amount
	_v = 0.0
	_resize()  # at once, so that it shows during a hit stop


## Holds the pose. `shake` is the direction and size of the rattle, in the visual's units.
func hit_stop(seconds: float, shake := Vector3.ZERO) -> void:
	if seconds >= _stop:
		_stop = seconds
		_stop_length = seconds
		_shake = shake


func _process(delta: float) -> void:
	if _stop > 0.0:
		_stop -= delta
		var left := maxf(_stop, 0.0) / _stop_length
		# Swaps sides about 30 times a second and fades out.
		var side := 1.0 if int(maxf(_stop, 0.0) * 30.0) % 2 == 0 else -1.0
		_place(_shake * side * left * intensity)
		return
	_place(Vector3.ZERO)
	if animation:
		_play(delta)
	var next := spring(_x, _v, target, frequency, damping, delta)
	_x = next.x
	_v = next.y
	_resize()


func _resize() -> void:
	var tall := clampf(1.0 + _x * intensity, 0.2, 3.0)
	# Keep the volume: what is lost in height comes back as width.
	if visual is Node3D:
		visual.scale = _base_scale * Vector3(1.0 / sqrt(tall), tall, 1.0 / sqrt(tall))
	else:
		visual.scale = _base_scale * Vector2(1.0 / tall, tall)


func _play(delta: float) -> void:
	if step_fps <= 0.0:
		animation.advance(delta)
		return
	_debt += delta
	var step := 1.0 / step_fps
	if _debt >= step:
		var whole := floorf(_debt / step) * step
		_debt -= whole
		animation.advance(whole)


func _place(offset: Vector3) -> void:
	if visual is Node3D:
		visual.position = _base_position + offset
	else:
		visual.position = _base_position + Vector2(offset.x, offset.y)


## Moves `value` towards `goal` and returns Vector2(new value, new velocity). Exact, so it gives
## the same motion at any frame rate. Use it for tails, hats, cameras, doors and menus too.
static func spring(value: float, velocity: float, goal: float, hertz: float, damp: float, delta: float) -> Vector2:
	var w := TAU * hertz
	var x := value - goal
	if damp >= 1.0:
		var e := exp(-w * delta)
		var k := velocity + w * x
		return Vector2(goal + e * (x + k * delta), e * (velocity - w * k * delta))
	var wd := w * sqrt(1.0 - damp * damp)
	var fade := exp(-damp * w * delta)
	var c := cos(wd * delta)
	var s := sin(wd * delta)
	return Vector2(
		goal + fade * (x * c + (velocity + damp * w * x) / wd * s),
		fade * (velocity * c - (damp * w * velocity + w * w * x) / wd * s))
