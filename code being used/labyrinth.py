from settings import *
from room import Rooms

""" This class will handle the creating of the layout of the labyrinth and also the creation of the rooms.
Therefore in the level class it should just be able to call something like labyrinth.create() and have the whole
thing function. Therefore this will need to not only handle the creating of the labyrinth shape but also level and
getting the correct room types. """


class Labyrinth:
    def __init__(self, level, size, player):
        self.player = player
        self.labyrinth_height = 9
        self.labyrinth_width = 9
        self.labyrinth_area = {}
        self.level = level
        self.size = size
        self.labyrinth = []
        self.room = {}
        self.create_labyrinth()
        self.current_room = self.room[0]

    # this runs every essential function for the dungeon to be made
    def create_labyrinth(self):
        self.init_labyrinth_map()
        self.init_labyrinth_path()
        self.init_labyrinth_level_rooms()
        # self.show_labyrinth()

    def init_labyrinth_map(self):
        for y in range(self.labyrinth_height):
            for x in range(self.labyrinth_width):
                self.labyrinth_area[x, y] = ""

    # this function creates that dungeon, initiates a random path within set borders for the player to traverse
    def init_labyrinth_path(self):
        adjacents = [[[-1, 0], ["left", "right"]], [[1, 0], ["right", "left"]], [[0, -1], ["up", "down"]],
                     [[0, 1], ["down", "up"]]]
        # previous_location = {}
        for i in range(self.size):
            if i == 0:
                self.room[i] = Rooms(self.level, "starting_room", self.player, True)
                self.labyrinth_area[4, 8] = self.room[i]
                self.room[i].set_location([4, 8])
            else:
                if i == self.size - 1:
                    if self.level == 1:
                        self.room[i] = Rooms(self.level, "boss_room", self.player, True)
                    elif self.level == 2:
                        self.room[i] = Rooms(self.level, "boss_two", self.player, True)
                    elif self.level == 3:
                        self.room[i] = Rooms(self.level, "boss_three", self.player, True)
                    else:
                        self.room[i] = Rooms(self.level, "boss_room", self.player, True)
                else:
                    self.room[i] = Rooms(self.level, "dark_room", self.player, False)
                while True:
                    new_location = random.choice(adjacents)
                    # print(tuple(x + y for x, y in zip(self.room[i-1].get_location(), new_location)))
                    # print(list(self.labyrinth_area))
                    if (tuple(x + y for x, y in
                              zip(self.room[i - 1].get_location(), new_location[0]))) in self.labyrinth_area:
                        if self.labyrinth_area[
                            self.room[i - 1].get_location()[0] + new_location[0][0], self.room[i - 1].get_location()[
                                                                                         1] + new_location[0][1]] == "":
                            self.labyrinth_area[self.room[i - 1].get_location()[0] + new_location[0][0],
                                                self.room[i - 1].get_location()[1] + new_location[0][1]] = self.room[i]
                            self.room[i].set_location([self.room[i - 1].get_location()[0] + new_location[0][0],
                                                       self.room[i - 1].get_location()[1] + new_location[0][1]])
                            self.room[i - 1].set_room_exit(new_location[1][0])
                            self.room[i].set_room_exit(new_location[1][1])
                            # self.room[i].set_room_entrance(new_location[1][1])
                            break

    # this prints the shape of the labyrinth to the console for debugging purposes
    def show_labyrinth(self):
        for y in range(self.labyrinth_height):
            for x in range(self.labyrinth_width):
                if self.labyrinth_area[x, y] == "":
                    print("⬛", end='')
                else:
                    print(self.labyrinth_area[x, y].get_symbol(), end='')
                    # self.labyrinth_area[x, y].room_setup(self.labyrinth_area)
            print("")
        # turns = []
        # for i in range(self.size - 1):
        #     turns.append(self.room[i].get_room_exit()[0])
        # print(turns)

    # This function is used to create the rooms that aren't essential to the dungeon, such as the trophy room
    def init_labyrinth_level_rooms(self):
        # this is incredibly unoptimized
        if self.level > 1:
            while True:
                adjacents = [[[-1, 0], ["left", "right"]], [[1, 0], ["right", "left"]], [[0, -1], ["up", "down"]],
                             [[0, 1], ["down", "up"]]]
                new_location = random.choice(adjacents)
                attached_room = random.randint(1, self.size - 2)
                if (tuple(x + y for x, y in
                          zip(self.room[attached_room].get_location(), new_location[0]))) in self.labyrinth_area:
                    if self.labyrinth_area[self.room[attached_room].get_location()[0] + new_location[0][0],
                    self.room[attached_room].get_location()[1] + new_location[0][1]] == "":
                        self.room[100] = Rooms(self.level, "trophy_room", self.player, True)
                        self.labyrinth_area[self.room[attached_room].get_location()[0] + new_location[0][0],
                                            self.room[attached_room].get_location()[1] + new_location[0][1]] = \
                            self.room[100]
                        self.room[100].set_location([self.room[attached_room].get_location()[0] + new_location[0][0],
                                                     self.room[attached_room].get_location()[1] + new_location[0][1]])
                        self.room[attached_room].set_room_exit(new_location[1][0])
                        self.room[100].set_room_exit(new_location[1][1])
                        break

    # this function gets the room that the player is going into upon exiting a door in another room
    def navigate_labyrinth(self):
        # debug(self.current_room.get_location())

        if self.current_room.check_exiting(self.player) == 1:
            self.player.rect.x = WIDTH / 2
            self.player.rect.y = HEIGHT / 2
            return True

        elif self.current_room.check_exiting(self.player) != 0:
            new_room = self.current_room.check_exiting(self.player)
            for enemy in self.current_room.enemies:
                self.current_room.enemies[enemy].previous_pos = [self.current_room.enemies[enemy].rect.x,
                                                                 self.current_room.enemies[enemy].rect.y]
                self.current_room.enemies[enemy].rect.x = 2000
                self.current_room.enemies[enemy].rect.y = 2000
            self.player.rect.x = new_room[1][0]
            self.player.rect.y = new_room[1][1]
            self.current_room = self.labyrinth_area[
                self.current_room.get_location()[0] + new_room[0][0],
                self.current_room.get_location()[1] + new_room[0][1]]
            self.current_room.enter()
        return self.current_room
