## Local QA driver launched with --script. The JSON plan is external to the game.
extends SceneTree

func _initialize() -> void:
    call_deferred("_observe")

func _fail(message: String) -> void:
    push_error(message)
    quit(1)

func _observe() -> void:
    var args := OS.get_cmdline_user_args()
    if args.size() != 1:
        _fail("Pass one observation plan filename after --")
        return
    var file := FileAccess.open(args[0], FileAccess.READ)
    if file == null:
        _fail("Cannot open observation plan")
        return
    var plan = JSON.parse_string(file.get_as_text())
    if not plan is Dictionary or not plan.get("steps") is Array or plan.steps.is_empty():
        _fail("Plan requires a nonempty steps array")
        return
    var scene := str(plan.get("scene", ProjectSettings.get_setting("application/run/main_scene")))
    if change_scene_to_file(scene) != OK:
        _fail("Cannot load test scene: " + scene)
        return
    await scene_changed
    var elapsed := 0
    for step in plan.steps:
        if not step is Dictionary:
            _fail("Expected a step object")
            return
        for key in ["press", "release", "sample_actions", "read"]:
            if not step.get(key, []) is Array:
                _fail(key + " must be an array")
                return
        for field in ["release", "press"]:
            for action in step.get(field, []):
                if not action is String or not InputMap.has_action(action):
                    _fail("Unknown input action: " + str(action))
                    return
                var event := InputEventAction.new()
                event.action = action
                event.pressed = field == "press"
                Input.parse_input_event(event)
        Input.flush_buffered_events()
        var count = step.get("frames", 1)
        if not (count is int or count is float) or count < 1 or count > 36000 or count != int(count):
            _fail("Step length must be between 1 and 36000 physics frames")
            return
        var frames := int(count)
        for frame in range(frames):
            await physics_frame
        elapsed += frames
        var values := {}
        for probe in step.get("read", []):
            if current_scene == null or not probe is Dictionary or not probe.get("node") is String or not probe.get("property") is String:
                _fail("Expected an active scene and string node/property keys")
                return
            var node := current_scene.get_node_or_null(NodePath(str(probe["node"])))
            var prop := StringName(probe["property"])
            if node == null or not prop in node:
                _fail("Missing node/property: " + str(probe))
                return
            values[str(probe.node) + "." + str(prop)] = var_to_str(node.get(prop))
        var pressed := []
        for action in step.get("sample_actions", []):
            if not action is String or not InputMap.has_action(action):
                _fail("Unknown sample action: " + str(action))
                return
            if Input.is_action_pressed(action):
                pressed.append(action)
        print("RAIN_OBSERVATION ", JSON.stringify({"frame": elapsed, "values": values, "pressed": pressed}))
    quit()
