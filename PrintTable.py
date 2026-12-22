import unicodedata

def display_width(text):
    text = str(text).replace("\033[91m", "").replace("\033[0m", "")
    total = 0
    for ch in str(text):
        if unicodedata.east_asian_width(ch) in ("W", "F"): #COUNT THOSE EMOJI AS 2 SPACE
            total += 2
        else:
            total += 1
    return total
def print_table(headers, rows, align="^"):
    #^ make it align to center
    print_rows = [headers]+rows
    widths = []
    for i in range(len(headers)):
        max_width = display_width(print_rows[0][i])
        for row in range(1, len(print_rows)):
            if max_width < display_width(print_rows[row][i]):
                max_width = display_width(print_rows[row][i])
        widths.append(max_width)
    def format_row(row1):
        formated_cells = []
        for i in range(len(row1)):
            text = str(row1[i])
            col_width = widths[i]
            pad_total = col_width - display_width(text)
            left_pad = pad_total // 2
            right_pad = pad_total - left_pad
            aligned = (" " * left_pad) + text + (" " * right_pad)
            formated_cells.append(aligned)
        return " | ".join(formated_cells)
    print(format_row(headers))
    for row in rows:
        print(format_row(row))