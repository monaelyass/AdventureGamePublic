from settings import *
from room import Rooms

""" This class will handle the creating of the layout of the labyrinth.
It will also handle calling the rooms into creation."""


class Labyrinth:

    # basic setup! max width and height of dungeon grid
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

    # this runs every essential function for the dungeon to be made in one concise little package
    def create_labyrinth(self):
        self.init_labyrinth_map()
        self.init_labyrinth_path()
        self.init_labyrinth_level_rooms()
        # self.show_labyrinth()

    # This initiates a map of grids for the dungeon to be placed upon, its size is equal to the width and height given
    def init_labyrinth_map(self):
        for y in range(self.labyrinth_height):
            for x in range(self.labyrinth_width):
                self.labyrinth_area[x, y] = ""

    # this function creates the dungeon and its rooms. It places them in a random path for the player to traverse
    def init_labyrinth_path(self):

        # basic information for placing rooms next to each other
        adjacents = [[[-1, 0], ["left", "right"]], [[1, 0], ["right", "left"]], [[0, -1], ["up", "down"]],
                     [[0, 1], ["down", "up"]]]

        ''' This is the main part of the function, essentially the backbone of the whole labyrinth
        it is a for i in range and depending on which i you're on a different room will be created
        when i == 0 a starting room with no enemies will be made
        when i is the final iteration a boss room is made
        everything in between is just the normal room'''

        for i in range(self.size):

            # starting room
            if i == 0:
                self.room[i] = Rooms(self.level, "starting_room", self.player, True)
                self.labyrinth_area[4, 8] = self.room[i]
                self.room[i].set_location([4, 8])
            else:

                # boss room
                if i == self.size - 1:
                    if self.level == 1:
                        self.room[i] = Rooms(self.level, "boss_room", self.player, True)
                    elif self.level == 2:
                        self.room[i] = Rooms(self.level, "boss_two", self.player, True)
                    elif self.level == 3:
                        self.room[i] = Rooms(self.level, "boss_three", self.player, True)
                    else:
                        self.room[i] = Rooms(self.level, "boss_room", self.player, True)

                # normal room
                else:
                    self.room[i] = Rooms(self.level, "dark_room", self.player, False)

                # placing rooms adjacent to each other, not outside of map, not on another room
                while True:
                    new_location = random.choice(adjacents)

                    # checking for if the room is inside the map
                    if (tuple(x + y for x, y in
                              zip(self.room[i - 1].get_location(), new_location[0]))) in self.labyrinth_area:

                        # checking for if the room is on another room
                        if self.labyrinth_area[
                            self.room[i - 1].get_location()[0] + new_location[0][0], self.room[i - 1].get_location()[
                                                                                         1] + new_location[0][1]] == "":
                            # setting room up with entrances and exits and setting its location
                            self.labyrinth_area[self.room[i - 1].get_location()[0] + new_location[0][0],
                                                self.room[i - 1].get_location()[1] + new_location[0][1]] = self.room[i]
                            self.room[i].set_location([self.room[i - 1].get_location()[0] + new_location[0][0],
                                                       self.room[i - 1].get_location()[1] + new_location[0][1]])
                            self.room[i - 1].set_room_exit(new_location[1][0])
                            self.room[i].set_room_exit(new_location[1][1])
                            break

    # this prints the shape of the labyrinth to the console for debugging purposes
    def show_labyrinth(self):
        for y in range(self.labyrinth_height):
            for x in range(self.labyrinth_width):
                if self.labyrinth_area[x, y] == "":
                    print("⬛", end='')
                else:
                    print(self.labyrinth_area[x, y].get_symbol(), end='')
            print("")

    # This function is used to create the rooms that aren't essential to the dungeon, such as the trophy room
    def init_labyrinth_level_rooms(self):
        # it is the same as the normal room creation but occurs after it and only on the second and third levels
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

        # if you are exiting the boss room and enter the next level this runs, it put the player in the middle
        if self.current_room.check_exiting(self.player) == 1:
            self.player.rect.x = WIDTH / 2
            self.player.rect.y = HEIGHT / 2
            return True

        # this is what executes if you are just entering another normal room
        elif self.current_room.check_exiting(self.player) != 0:
            new_room = self.current_room.check_exiting(self.player)
            # despawning enemies in current room so they don't travel through rooms
            for enemy in self.current_room.enemies:
                self.current_room.enemies[enemy].previous_pos = [self.current_room.enemies[enemy].rect.x,
                                                                 self.current_room.enemies[enemy].rect.y]
                self.current_room.enemies[enemy].rect.x = 2000
                self.current_room.enemies[enemy].rect.y = 2000

            # get new room info and enter it
            self.player.rect.x = new_room[1][0]
            self.player.rect.y = new_room[1][1]
            self.current_room = self.labyrinth_area[
                self.current_room.get_location()[0] + new_room[0][0],
                self.current_room.get_location()[1] + new_room[0][1]]
            self.current_room.enter()
        return self.current_room
