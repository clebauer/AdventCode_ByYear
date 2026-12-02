
def txt_file_to_list(file_num):
    with open(f"../inputs/{file_num}.txt", "r", encoding="utf-8") as file:
        lines = file.read().splitlines()
    return lines[0]
