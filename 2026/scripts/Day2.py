from shared import txt_file_to_list

################
#### SHARED ####
################

prog_input = txt_file_to_list(2)
prog_input_list = list(prog_input)

colors_list = 'roygbv'*1000

################
#### PART 1 ####
################

def part_1(colors, prog_list):
    distance = 0
    colors = colors[1:]

    for x in prog_list:
        idx = colors.index(x)
        colors = colors[idx+1:]
        distance += idx + 1

    print('total simple distance sum:', distance)

part_1(colors_list, prog_input_list.copy())

################
#### PART 2 ####
################
def part_2(colors, prog_list):
    distance = 0

    new_prog = ''
    for x in range(len(prog_list)):
        val_set = set(prog_list)
        items = [(y, colors.index(y)) for y in val_set]
        col, idx = max(items, key=lambda x: x[1])
        new_prog += col
        distance += idx + 1
        colors = colors[idx+1:]
        prog_list.remove(col)
    print('total complex distance:', distance)

part_2(colors_list, prog_input_list.copy())