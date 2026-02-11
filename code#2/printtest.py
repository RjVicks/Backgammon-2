""" code for improved 
        print("\n")
        for i in range(1,7):
            line = (f"line{i}")
            for point_index in range(13,25):
                if i <= self.points[point_index][1]:
                    if self.points[point_index][1] == 6:
                        line = line + "+"
                    elif self.points[point_index][0] == "Yellow":
                        line = line + "X"
                    elif self.points[point_index][0] == "Purple":
                        line = line + "O"
                    else:
                        line = line + (" ")
                else:
                    line = line + " chicken "
            print(line)"""


line = ""
for i in range(1,8):
    line = line + "+"
    line = line + str(i)
print(line)