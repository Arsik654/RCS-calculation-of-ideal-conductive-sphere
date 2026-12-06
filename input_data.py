class InputData:
    def __init__(self, input_file, variant):
        self.input_file = input_file
        self.data = []
        self.variant = variant

    def get_data(self):
        with open(self.input_file) as file:
            for line in file.readlines():
                parts = line.split()
                values = []
                for current_part_index in range(1, len(parts)):
                    values.append(parts[current_part_index].split('=')[1].strip(';'))
                self.data.append({'diameter': float(values[0]), 'fmin': float(values[1]), 'fmax': float(values[2])})

        return self.data[self.variant - 1]

