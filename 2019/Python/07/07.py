import itertools
from intcode import IntCode, IC_SIGS

program = [int(x.strip()) for x in open('input', 'r').read().strip().split(',')]

phase_settings = itertools.permutations([0,1,2,3,4,])

max_output = 0
for ps in phase_settings:
    outputs = [0]
    for phase in ps:
        gen = (x for x in (phase, outputs[-1]))
        input_function = lambda: next(gen)
        output_function = outputs.append
        computer = IntCode(program, input_function=input_function, output_function=output_function)
        computer.run()
    max_output = max(max_output, outputs[-1])

print("Part 1:", max_output)

phase_settings = itertools.permutations([5,6,7,8,9])

end_vals = []
for ps in phase_settings:
    amps = [IntCode(program, input_function=None, output_function=None) for input_function in ps]
    for phase, amp  in zip(ps, amps):
        res = amp.run()
        assert (res == IC_SIGS.IN)
        amp.run(phase)

    next_value = 0
    i = 0
    final_value = None
    last_output = None
    while True:
        amp = amps[i]
        pending_input = next_value
        while True:
            res = amp.run(pending_input)
            pending_input = None
            if res == IC_SIGS.IN:
                pending_input = next_value
                continue
            if res is None:
                if i == len(amps) - 1:
                    final_value = last_output
                    break
            else:
                next_value = res
                last_output = res
            break
        i = (i + 1) % len(amps)
        if final_value is not None:
            break
    end_vals.append(final_value)

print("Part 2:", max(end_vals))