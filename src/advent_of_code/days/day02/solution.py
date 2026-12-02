program = "ggyogrvoogvorryrvgogovvggrggogoogoyvgggyggyyvoorggogovgggoovyrgvgrgvygvggyggogrorrogovvovoyvgoogvogygovygovovrvgyvooyooggvrgvogvroovgoggooygygrogooyvooygygogyyoyoorgvvvggorygoogggogovvyroggoggoggyggogrggyvggvvggoorggogvggorvrgvvoogoyrggyyyyyorrrvvvogygyvrvgovrgygyvgoovorgoyggvoygyrgggggyggogvoyggrgyggvogooorgvyogyoorgygggovgrvyooygoyorogggygyroororroygroyroygoryyogooggyygggyovgggoygyvrovvgrvgovoooorgggyvogvvvorvooggovoyyovyvgovvggovgvooooogorogogooygyovyvorgvoooooyoygvyyggggyogrvoyogogvgyrrvggygggyvgvggyggvggyyorrrgogogogvyyvvogyvoygyvyvvoyrrgvgvgggrgoyyoyygooggorooyrgorvooyrrygoogyroogggrorgggygogyoovgyrgyovgrvgovogryyvgygvgyvoggyrygyrgvooyoygvyrorvyoogrooyvyogogyyoggvgoorovovrgggoggvgyrggoygyggyrrgygvyoyooygrgvvgovgygoogvyrrgoovgvgryoggoggrogoyyrrvggogogoogrorovoooooyoyooooogrvgororyvoggrovrooogyvggrgorgygryvogvgogvooovoovggrggvgyvgyvyogoyovgvgogorvgvyovyryyggyggvgrovrvgvrgroyyrvrgyggygoygyvggrygoygogoggyvroygvgooryrgyyygyroygyovgo"
colours = "roygbv"
start_colour = colours[0]

def run_program(input, result_label: str = "Result"):
    frame = colours * 2
    current_colour = start_colour
    movements = []
    step_counter = 0

    for waypoint in input:
        position = frame.index(current_colour)
        next_steps = frame[position+1:]
        steps_to_next_position = next_steps.index(waypoint) + 1
        movements.append((current_colour, waypoint, steps_to_next_position))
        step_counter += steps_to_next_position
        current_colour = waypoint

    print(f"{result_label} - Total steps: {step_counter}")

def exec_part_one():
    run_program(program, "Part one")

def exec_part_two():
    distinct_colours = set(program)
    colour_counts = {colour: program.count(colour) for colour in distinct_colours}
    # print(f"Part two - Distinct colours: {distinct_colours}")
    # print(f"Part two - Colour counts: {colour_counts}")
    new_program = ""
    for colour in [start_colour, *reversed(colours[1:])]:
        new_program += colour * colour_counts.get(colour, 0)
    run_program(new_program, "Part two")

exec_part_one()
exec_part_two()