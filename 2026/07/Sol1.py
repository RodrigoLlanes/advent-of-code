from pycp.all import run, Point

def main(lines: list[str]):
    relative_positions = {}
    between_positions = {}
    locations = {}

    for line in lines:
        if ' is at ' in line:
            tag, position = line.split(' is at ')
            position = Point(*map(int, position.split(',')))
            locations[tag] = position
        elif ' is between ' in line:
            tag, position = line.split(' is between ')
            a, b = position.split(' and ')
            between_positions[tag] = (a, b)
        else:
            tag, position = line.split(' is ')
            position, relative_to = position.split(' from ')
            position = Point(*map(int, position.split(',')))
            relative_positions[tag] = (position, relative_to)

    while 'SHOVEL' not in locations:
        used = []
        for tag, (position, relative_to) in relative_positions.items():
            if relative_to in locations:
                locations[tag] = locations[relative_to] + position
                used.append(tag)
        for tag in used:
            del relative_positions[tag]

        used = []
        for tag, (a, b) in between_positions.items():
            if a in locations and b in locations:
                locations[tag] = (locations[a] + locations[b])//2
                used.append(tag)
        for tag in used:
            del between_positions[tag]

    print(','.join(map(str, locations['SHOVEL'])))





if __name__ == '__main__':
    run(main)
