import sys
import os
import hashlib
import logging
logging.basicConfig(stream=sys.stdout, level=logging.DEBUG)
import dcx_handler
import bnd_rebuilder
import randomize_item_table
import randomizer_options as rng_opt
import chr_init_param as cip
import random

GAME_PARAM_DIR = r"C:\games\DARK SOULS REMASTERED\param\GameParam"
DCX_PATH = os.path.join(GAME_PARAM_DIR, "GameParam.parambnd.dcx")
OUT_DIR = os.path.join(os.path.dirname(__file__), "output")

def main():
    raw_seed = sys.argv[1] if len(sys.argv) > 1 else str(random.randrange(10**9))
    seed = int(hashlib.sha256(raw_seed.encode('utf-8')).hexdigest(), 16) % (2**31)
    os.makedirs(OUT_DIR, exist_ok=True)

    print("Reading " + DCX_PATH)
    with open(DCX_PATH, "rb") as f:
        dcx_data = f.read()
    bnd_data = dcx_handler.uncompress_dcx_content(dcx_data)
    files = bnd_rebuilder.unpack_bnd(bnd_data)

    name_to_data = {}
    for (file_id, filepath, filedata) in files:
        name = filepath.replace("\\", "/").split("/")[-1]
        name_to_data[name] = (file_id, filepath, filedata)

    options = rng_opt.RandomizerOptions(
        rng_opt.RandOptDifficulty.EASY,
        True, True, True,
        rng_opt.RandOptStartItemsDifficulty.COMBINED_POOL_AND_2H,
        rng_opt.RandOptGameVersion.PTDE,
        False)
    rng = random.Random()
    rng.seed(seed)

    (table, given_cip) = randomize_item_table.build_table(options, rng, None)
    result_ilp = table.build_itemlotparam()
    result_slp = table.build_shoplineup()
    cheat_string = table.build_cheatsheet(show_event_flags=True)

    def replace_param(param_name, new_data):
        if param_name in name_to_data:
            old = name_to_data[param_name]
            name_to_data[param_name] = (old[0], old[1], new_data)

    replace_param("ItemLotParam.param", result_ilp.export_as_binary())
    replace_param("ShopLineupParam.param", result_slp.export_as_binary())
    replace_param("CharaInitParam.param", given_cip.export_as_binary())

    new_files = [name_to_data[name] for name in name_to_data]
    new_bnd = bnd_rebuilder.repack_bnd(new_files)
    out_dcx = dcx_handler.compress_dcx_content(new_bnd)

    out_path = os.path.join(OUT_DIR, "GameParam.parambnd.dcx")
    with open(out_path, "wb") as f:
        f.write(out_dcx)
    print("Written: " + out_path)
    with open(os.path.join(OUT_DIR, "cheatsheet.txt"), "w", encoding="utf-8") as f:
        f.write(cheat_string)
    hint_string = table.build_hintsheet()
    with open(os.path.join(OUT_DIR, "hintsheet.txt"), "w", encoding="utf-8") as f:
        f.write(hint_string)

    for ext, data in [("ItemLotParam.param", result_ilp.export_as_binary()),
                       ("ShopLineupParam.param", result_slp.export_as_binary()),
                       ("CharaInitParam.param", given_cip.export_as_binary())]:
        with open(os.path.join(OUT_DIR, ext), "wb") as f:
            f.write(data)

    game_dcx = os.path.join(GAME_PARAM_DIR, "GameParam.parambnd.dcx")
    import shutil
    shutil.copy2(out_path, game_dcx)
    print("Copied to " + game_dcx)

    print("\n=== DONE ===")
    print("Seed: " + str(raw_seed))

if __name__ == "__main__":
    main()
