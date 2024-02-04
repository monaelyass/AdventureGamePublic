import random
# 🟨 ⬛


class Dungeon:
  def __init__(self, level, size):
    self.dungeon_height = 5
    self.dungeon_width = 5
    self.dungeon_area = {}
    self.level = level
    self.size = size
    self.dungeon = []
    self.room = {}
  
  def init_dungeon_map(self):
    for y in range(self.dungeon_height):
      for x in range(self.dungeon_width):
        self.dungeon_area[x, y] = ""

  def init_dungeon_path(self):
    adjacents = [[[-1, 0], ["left", "right"]], [[1, 0], ["right", "left"]], [[0, -1], ["up", "down"]], [[0, 1], ["down", "up"]]]
    previous_location = {}
    for i in range(self.size):
      self.room[i] = Rooms(i+1, 1, ["main_room", "🟨"])
      if i == 0:
        self.dungeon_area[2, 4] = self.room[i]
        self.room[i].set_location([2,4])
      else:
        while True:
          new_location = random.choice(adjacents)
          # print(tuple(x + y for x, y in zip(self.room[i-1].get_location(), new_location)))
          # print(list(self.dungeon_area))
          if (tuple(x + y for x, y in zip(self.room[i-1].get_location(), new_location[0]))) in self.dungeon_area:
            if self.dungeon_area[self.room[i-1].get_location()[0] + new_location[0][0], self.room[i-1].get_location()[1] + new_location[0][1]] == "":
              self.dungeon_area[self.room[i-1].get_location()[0] + new_location[0][0], self.room[i-1].get_location()[1] + new_location[0][1]] = self.room[i]
              self.room[i].set_location([self.room[i-1].get_location()[0] + new_location[0][0], self.room[i-1].get_location()[1] + new_location[0][1]])
              self.room[i-1].set_room_exit(new_location[1][0])
              self.room[i].set_room_entrance(new_location[1][1])
              break

  def show_dungeon(self):
    turns = []
    for y in range(self.dungeon_height):
      for x in range(self.dungeon_width):
        if self.dungeon_area[x, y] == "":
          print("⬛", end = '')
        else:
          print(self.dungeon_area[x, y].show_symbol(), end = '')
      print("")
    for i in range(self.size-1):
      turns.append(self.room[i].get_room_exit())
    print(turns)

class Rooms:
  def __init__(self, room_number, level, room_type):
    self.room_height = 10
    self.room_width = 15
    self.room_area = {}
    self.level = level
    self.symbol = room_type[1]
    self.location = {}
    self.room_entrance = ""
    self.room_exit = ""
    

  def init_room_map(self):
    for y in range(self.room_height):
      for x in range(self.room_width):
        self.room_area[x, y] = ""

  def show_symbol(self):
    return self.symbol

  def set_location(self, location):
    self.location = location

  def get_location(self):
    return self.location

  def set_room_entrance(self, entrance):
    self.room_entrance = entrance

  def set_room_exit(self, exit):
    self.room_exit = exit

  def get_room_entrance(self):
    return self.room_entrance

  def get_room_exit(self):
    return self.room_exit
  
testing_dungeon = Dungeon(1, 5)
testing_dungeon.init_dungeon_map()
testing_dungeon.init_dungeon_path()
testing_dungeon.show_dungeon()
