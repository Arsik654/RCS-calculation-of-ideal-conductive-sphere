from conductive_sphere_builder import ConductiveSphereBuilder
from input_data import InputData
from document_writer import DocumentWriter
from graph_builder import GraphBuilder

variant_data = InputData('task_rcs_01.txt', 8)
data = variant_data.get_data()

analyzed_sphere = ConductiveSphereBuilder(data['diameter'])

number = 1
result = []
list_of_frequencies = []
list_of_rcs = []

for frequency in range(int(data['fmin']), int(data['fmax'] + 1), int((data['fmax'] - data['fmin']) / 250)):
    rcs = analyzed_sphere.calculate_rcs(frequency)
    result.append({'N': number, 'frequency': frequency, 'lambda': 3e8 / frequency, 'RCS': rcs})
    list_of_frequencies.append(frequency)
    list_of_rcs.append(rcs)
    number += 1

result_writer = DocumentWriter(result, 'results.csv')
result_writer.write_file()

graph_builder = GraphBuilder(list_of_frequencies, list_of_rcs)
graph_builder.build_graph()