
class RandOptDifficulty:
    EASY = 0
    MEDIUM = 1
    HARD = 2
    
    @classmethod
    def as_string(cls, diff):
        if diff == cls.EASY:
            return "Fair"
        elif diff == cls.MEDIUM:
            return "Unfair"
        elif diff == cls.HARD:
            return "Very Unfair"
        else:
            return ""

class RandOptStartItemsDifficulty:
    SHIELD_AND_1H = 0
    SHIELD_AND_2H = 1
    COMBINED_POOL_AND_2H = 2
    
    @classmethod
    def as_string(cls, diff):
        if diff == cls.SHIELD_AND_1H:
            return "Shield & 1H Weapon"
        elif diff == cls.SHIELD_AND_2H:
            return "Shield & 1/2H Weapon"
        elif diff == cls.COMBINED_POOL_AND_2H:
            return "Shield/Weapon & Weapon"
        else:
            return ""
            
class RandOptGameVersion:
    PTDE = "DARK SOULS: Prepare To Die Edition"
    REMASTERED = "DARK SOULS: REMASTERED"
    
    @classmethod
    def as_string(cls, version):
        if version == cls.PTDE:
            return cls.PTDE
        elif version == cls.REMASTERED:
            return cls.REMASTERED
        else:
            return ""

class RandomizerOptions:
    def __init__(self, difficulty, fashion_souls,
     use_lordvessel, use_lord_souls, start_items_diff,
     game_version, randomize_npc_armor):
         self.difficulty = difficulty
         self.fashion_souls = fashion_souls
         self.use_lordvessel = use_lordvessel
         self.use_lord_souls = use_lord_souls
         self.start_items_diff = start_items_diff
         self.game_version = game_version
         self.randomize_npc_armor = randomize_npc_armor
         
    def bool_option_to_string(self, b):
        if b:
            return "On"
        else:
            return "Off"
         
    def as_string(self):
        return_string = "Randomizer Settings:\n"
        return_string += "  Game Version: " + RandOptGameVersion.as_string(self.game_version) + "\n"
        return_string += "  Difficulty: " + RandOptDifficulty.as_string(self.difficulty) + "\n"
        return_string += "  Fashion Souls: " + self.bool_option_to_string(self.fashion_souls) + "\n"
        return_string += "  Keys: Always Vanilla\n"
        return_string += "  Soul Items: Always Vanilla\n"
        return_string += "  Starting Items: " + RandOptStartItemsDifficulty.as_string(self.start_items_diff) + "\n"
        return_string += "  Laundromat Mixup: " + self.bool_option_to_string(self.randomize_npc_armor) + "\n"
        return return_string
