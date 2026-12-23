def load_weapons(weapon_filename):
    weapons_list = []
    current_weapon_index = 0

    if not weapon_filename:
        print("WARNING: Filename with weapons data was not set!")
        return weapons_list, current_weapon_index

    weapon_filepath = "./weapon_data/{}.json".format(weapon_filename)

    try:
        with open(weapon_filepath) as f:
            weapons_data = json.load(f)
    except:
        return weapons_list, current_weapon_index

    weapons_list = weapons_data

    for i, weapon in enumerate(weapons_list):
        if weapon["name"]:
            try:
                image = load_image_from_file("./weapon_data/{}_img\{}".format(weapon_filename, weapon["name"] + '.png'))
                weapons_list[i]["image"] = image
            except:
                weapons_list[i]["image"] = None
                print(weapon["name"],"Image not found; -> NUM5")
        else:
            weapons_list[i]["image"] = None

    return weapons_list, current_weapon_index


def process_no_recoil( weapons_list, current_weapon_index, no_recoil):
    shot_index = 0
    prev_x = 0
    prev_y = 0
    time_points = weapons_list[current_weapon_index]["time_points"]


    prev_time = 0
    mx = weapons_list[current_weapon_index]["x"]
    my = weapons_list[current_weapon_index]["y"]
    t = 0
    start = time.time()
    weapon_name = weapons_list[current_weapon_index]["name"]
    spec = False

    #if weapon_name in ('prowler','nemesis'): spec = len(mx)
    while is_lmb_pressed() or spec:

        if spec and shot_index>=spec: spec=False
        if t < time.perf_counter():

            if shot_index < len(mx):
                dx = -(mx[shot_index] - prev_x)/INGAME_SENSE
                dy = -(my[shot_index] - prev_y)/INGAME_SENSE
                prev_x = mx[shot_index]
                prev_y = my[shot_index]
                #print("why?",dx,dy)
                mouse_move_relative(dx, dy)
                print(shot_index,round((time.time() - start)*1000),time_points[shot_index]-prev_time)
                t = time.perf_counter() + (time_points[shot_index]-prev_time)/1000 - 0.0001
                prev_time = time_points[shot_index]
                start = time.time()
                shot_index += 1
