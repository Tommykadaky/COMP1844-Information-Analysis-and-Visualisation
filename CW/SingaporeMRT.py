import numpy as np
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

# COMP1844 Coursework - Singapore MRT network visualised with NetworkX
# Task 1: network map, Task 2: total and average distance

# Conversion factor from kilometres to miles
KM_TO_MILES = 0.621371

# Estimated travel time = distance / average speed + stop time at station
AVERAGE_SPEED_KMH = 45
DWELL_TIME_MIN = 0.5

# Colour of each line and of interchange stations
LINES = {
    'North South Line': '#D42E12',
    'North East Line': '#9900AA',
    'Circle Line': '#FF8800',
    'Downtown Line': '#0279C7',
    'East West Line': '#34A981'
}
INTERCHANGE_COLOUR = 'white'
INTERCHANGE_OUTLINE = 'black'


# ---------------------------------------------------------------------------
# Task 1 - user selects the edge attribute to visualise
# ---------------------------------------------------------------------------
def select_unit():
    """Ask the user which edge attribute (km or miles) to show on the map."""
    print('Singapore MRT network - choose the distance unit for the map')
    print('  1 - kilometres (km)')
    print('  2 - miles (mi)')
    print('The estimated travel time (minutes) is shown with either unit.')
    while True:
        choice = input('Enter 1 or 2: ').strip().lower()
        if choice in ('1', 'km', 'kilometres', 'kilometers'):
            return 'km'
        if choice in ('2', 'mi', 'miles', 'mile'):
            return 'miles'
        print('Invalid choice, please enter 1 or 2.')


unit = select_unit()

# ---------------------------------------------------------------------------
# Task 1 - build the graph data structure
# ---------------------------------------------------------------------------
MyGraph = nx.Graph()

# Stations: name, position, line, label offset, label alignment
stations = [
    # North South Line
    ('Yio Chu Kang', (-5.5, 5.4), 'North South Line', (0.2, 0.0), 'left'),
    ('Ang Mo Kio', (-5.5, 4.4), 'North South Line', (0.2, 0.0), 'left'),
    ('Bishan', (-5.5, 3.0), 'Interchange', (0.2, 0.25), 'left'),
    ('Braddell', (-5.5, 1.9), 'North South Line', (0.2, 0.0), 'left'),
    ('Toa Payoh', (-5.5, 0.9), 'North South Line', (0.2, 0.0), 'left'),
    ('Novena', (-5.5, -0.3), 'North South Line', (0.2, 0.0), 'left'),
    # Circle Line
    ('Lorong Chuan', (-4.25, 3.0), 'Circle Line', (0.0, 0.3), 'center'),
    ('Serangoon', (-3.0, 3.0), 'Interchange', (0.2, 0.15), 'left'),
    ('Bartley', (-2.0, 2.0), 'Circle Line', (0.2, 0.0), 'left'),
    ('Tai Seng', (-1.0, 1.0), 'Circle Line', (-0.2, 0.0), 'right'),
    ('MacPherson', (0.0, 0.0), 'Interchange', (-0.2, 0.0), 'right'),
    ('Paya Lebar', (0.5, -1.2), 'Interchange', (0.2, 0.0), 'left'),
    ('Dakota', (0.5, -2.25), 'Circle Line', (0.2, 0.0), 'left'),
    ('Mountbatten', (-0.4, -3.1), 'Circle Line', (0.2, -0.1), 'left'),
    # North East Line
    ('Boon Keng', (-3.6, 0.2), 'North East Line', (-0.2, 0.0), 'right'),
    ('Potong Pasir', (-3.0, 1.0), 'North East Line', (-0.2, 0.0), 'right'),
    ('Woodleigh', (-3.0, 2.0), 'North East Line', (-0.2, 0.0), 'right'),
    ('Kovan', (-2.0, 4.0), 'North East Line', (0.2, 0.0), 'left'),
    ('Hougang', (-1.0, 5.0), 'North East Line', (0.2, 0.0), 'left'),
    # Downtown Line
    ('Bendemeer', (-3.0, -2.1), 'Downtown Line', (-0.2, 0.0), 'right'),
    ('Geylang Bahru', (-2.0, -1.4), 'Downtown Line', (-0.2, 0.0), 'right'),
    ('Mattar', (-1.0, -0.7), 'Downtown Line', (-0.2, 0.0), 'right'),
    ('Ubi', (1.0, 0.7), 'Downtown Line', (-0.2, 0.0), 'right'),
    ('Kaki Bukit', (2.0, 1.4), 'Downtown Line', (-0.2, 0.0), 'right'),
    ('Bedok North', (3.2, 1.4), 'Downtown Line', (0.0, 0.3), 'center'),
    # East West Line
    ('Lavender', (-3.4, -3.95), 'East West Line', (-0.2, 0.0), 'right'),
    ('Kallang', (-2.2, -3.1), 'East West Line', (-0.2, 0.0), 'right'),
    ('Aljunied', (-1.0, -2.25), 'East West Line', (-0.2, 0.0), 'right'),
    ('Eunos', (1.75, -0.35), 'East West Line', (0.2, -0.05), 'left'),
    ('Kembangan', (3.0, 0.5), 'East West Line', (0.2, -0.05), 'left'),
    ('Bedok', (4.25, 1.35), 'East West Line', (0.0, -0.32), 'center'),
]

# Add the stations (nodes) to the graph
for name, position, line, offset, align in stations:
    if line == 'Interchange':
        colour = INTERCHANGE_COLOUR
        outline = INTERCHANGE_OUTLINE
    else:
        colour = LINES[line]
        outline = LINES[line]
    MyGraph.add_node(name, npos=position, ccn=colour, cco=outline,
                     loff=offset, lalign=align)

# Connections: station A, station B, line, distance in km
connections = [
    # North South Line
    ('Yio Chu Kang', 'Ang Mo Kio', 'North South Line', 1.4),
    ('Ang Mo Kio', 'Bishan', 'North South Line', 2.1),
    ('Bishan', 'Braddell', 'North South Line', 1.2),
    ('Braddell', 'Toa Payoh', 'North South Line', 0.9),
    ('Toa Payoh', 'Novena', 'North South Line', 1.4),
    # Circle Line
    ('Bishan', 'Lorong Chuan', 'Circle Line', 1.7),
    ('Lorong Chuan', 'Serangoon', 'Circle Line', 1.1),
    ('Serangoon', 'Bartley', 'Circle Line', 1.0),
    ('Bartley', 'Tai Seng', 'Circle Line', 1.2),
    ('Tai Seng', 'MacPherson', 'Circle Line', 1.1),
    ('MacPherson', 'Paya Lebar', 'Circle Line', 1.0),
    ('Paya Lebar', 'Dakota', 'Circle Line', 1.1),
    ('Dakota', 'Mountbatten', 'Circle Line', 0.7),
    # North East Line
    ('Boon Keng', 'Potong Pasir', 'North East Line', 1.5),
    ('Potong Pasir', 'Woodleigh', 'North East Line', 0.9),
    ('Woodleigh', 'Serangoon', 'North East Line', 1.2),
    ('Serangoon', 'Kovan', 'North East Line', 1.7),
    ('Kovan', 'Hougang', 'North East Line', 1.5),
    # Downtown Line
    ('Bendemeer', 'Geylang Bahru', 'Downtown Line', 1.3),
    ('Geylang Bahru', 'Mattar', 'Downtown Line', 1.4),
    ('Mattar', 'MacPherson', 'Downtown Line', 0.8),
    ('MacPherson', 'Ubi', 'Downtown Line', 1.1),
    ('Ubi', 'Kaki Bukit', 'Downtown Line', 1.2),
    ('Kaki Bukit', 'Bedok North', 'Downtown Line', 1.1),
    # East West Line
    ('Lavender', 'Kallang', 'East West Line', 1.0),
    ('Kallang', 'Aljunied', 'East West Line', 1.4),
    ('Aljunied', 'Paya Lebar', 'East West Line', 1.1),
    ('Paya Lebar', 'Eunos', 'East West Line', 1.2),
    ('Eunos', 'Kembangan', 'East West Line', 1.1),
    ('Kembangan', 'Bedok', 'East West Line', 1.9),
]

# Add the connections (edges) with km, miles and minutes
for station_a, station_b, line, km in connections:
    miles = round(km * KM_TO_MILES, 2)
    minutes = round(km / AVERAGE_SPEED_KMH * 60 + DWELL_TIME_MIN, 1)
    MyGraph.add_edge(station_a, station_b, cce=LINES[line],
                     line=line, km=km, miles=miles, minutes=minutes)

# Check that the graph is connected
if not nx.is_connected(MyGraph):
    print('Warning: the transport network is not connected.')

# ---------------------------------------------------------------------------
# Task 2 - total length and average distance
# ---------------------------------------------------------------------------
km_values = np.array(list(nx.get_edge_attributes(MyGraph, 'km').values()))
mile_values = np.array(list(nx.get_edge_attributes(MyGraph, 'miles').values()))
minute_values = np.array(list(nx.get_edge_attributes(MyGraph, 'minutes').values()))

total_km = np.sum(km_values)
total_miles = np.sum(mile_values)
average_km = np.mean(km_values)
average_miles = np.mean(mile_values)
total_minutes = np.sum(minute_values)
average_minutes = np.mean(minute_values)

# ---------------------------------------------------------------------------
# Extra - betweenness centrality (importance of each station)
# ---------------------------------------------------------------------------
centrality = nx.betweenness_centrality(MyGraph, weight='km')
nx.set_node_attributes(MyGraph, centrality, 'bc')
most_central = max(centrality, key=centrality.get)

# ---------------------------------------------------------------------------
# Task 1 - visualise the graph
# ---------------------------------------------------------------------------
# Read the attributes from the graph
pos = nx.get_node_attributes(MyGraph, 'npos')
nodecolour = nx.get_node_attributes(MyGraph, 'ccn')
nodeoutline = nx.get_node_attributes(MyGraph, 'cco')
edgecolour = nx.get_edge_attributes(MyGraph, 'cce')
edgevalues = nx.get_edge_attributes(MyGraph, unit)
edgeminutes = nx.get_edge_attributes(MyGraph, 'minutes')
# Edge labels: selected distance and travel time
if unit == 'km':
    edgelabels = {edge: f'{value:.1f} km\n{edgeminutes[edge]:.1f} min'
                  for edge, value in edgevalues.items()}
else:
    edgelabels = {edge: f'{value:.2f} mi\n{edgeminutes[edge]:.1f} min'
                  for edge, value in edgevalues.items()}

# Make vertical labels read in the same direction
for (station_a, station_b) in list(edgelabels):
    if pos[station_a][0] == pos[station_b][0] and pos[station_a][1] > pos[station_b][1]:
        edgelabels[(station_b, station_a)] = edgelabels.pop((station_a, station_b))
labeloffset = nx.get_node_attributes(MyGraph, 'loff')
labelalign = nx.get_node_attributes(MyGraph, 'lalign')

NodeList = list(nodecolour.values())
OutlineList = list(nodeoutline.values())
EdgeList = list(edgecolour.values())
# Node size depends on betweenness centrality
NodeSizeList = [180 + 700 * value
                for value in nx.get_node_attributes(MyGraph, 'bc').values()]

fig, ax = plt.subplots(figsize=(13, 10))

# Draw the edges and the nodes
nx.draw_networkx_edges(MyGraph, pos, ax=ax, edge_color=EdgeList, width=3.5)
nx.draw_networkx_nodes(MyGraph, pos, ax=ax, node_color=NodeList,
                       node_size=NodeSizeList, edgecolors=OutlineList,
                       linewidths=2)

# Draw the edge labels
label_text = nx.draw_networkx_edge_labels(
    MyGraph, pos, ax=ax, edge_labels=edgelabels, font_size=7.5, rotate=True,
    bbox=dict(boxstyle='round,pad=0.15', fc='white', ec='none'))

for text in label_text.values():
    if np.isclose(text.get_rotation(), 270.0):
        text.set_rotation(90.0)

# Station names
for name in MyGraph.nodes:
    x, y = pos[name]
    dx, dy = labeloffset[name]
    ax.text(x + dx, y + dy, s=name, fontsize=10,
            ha=labelalign[name], va='center')

# Key (legend)
for line, colour in LINES.items():
    ax.plot([], [], color=colour, linewidth=2, label=line)
ax.plot([], [], linestyle='none', marker='o', markersize=10,
        markerfacecolor=INTERCHANGE_COLOUR, markeredgecolor=INTERCHANGE_OUTLINE,
        markeredgewidth=2,
        label='Interchange')
key = ax.legend(title='Key', loc='lower right', frameon=True,
                edgecolor='black', fontsize=10, labelcolor='linecolor')
key.get_texts()[-1].set_color('black')

# Summary box with the Task 2 results
summary = ('Network summary\n'
           f'Stations: {MyGraph.number_of_nodes()}\n'
           f'Total length: {total_km:.1f} km / {total_miles:.1f} mi\n'
           f'Average distance: {average_km:.2f} km / {average_miles:.2f} mi\n'
           f'Total travel time: {total_minutes:.1f} min\n'
           f'Average travel time: {average_minutes:.2f} min\n'
           f'Most central station: {most_central}\n'
           '(node size = betweenness centrality)')
ax.text(5.2, 5.6, summary, fontsize=10, ha='right', va='top', multialignment='left',
        bbox=dict(boxstyle='round,pad=0.5', fc='white', ec='black'))

title_text = ('distances in ' + ('kilometres' if unit == 'km' else 'miles')
              + ' and estimated travel time in minutes')
ax.set_title('Singapore MRT - part of the network (' + title_text + ')',
             fontsize=13)

# Hide the axes and remove unused space
ax.axis('off')
ax.set_xlim(-6.0, 5.3)
ax.set_ylim(-4.4, 5.8)
plt.tight_layout()
plt.show()


# ---------------------------------------------------------------------------
# Task 2 - display the results on the screen
# ---------------------------------------------------------------------------
print()
print('Transport network summary')
print('Number of stations:', MyGraph.number_of_nodes())
print('Number of single-edge connections:', MyGraph.number_of_edges())
print(f'Total length of the network: {total_km:.2f} km / '
      f'{total_miles:.2f} miles')
print(f'Average distance between connected stations: {average_km:.2f} km / '
      f'{average_miles:.2f} miles')
print(f'Estimated total travel time: {total_minutes:.1f} minutes '
      f'(average speed {AVERAGE_SPEED_KMH} km/h, '
      f'{DWELL_TIME_MIN} min stop at each station)')
print(f'Average travel time between connected stations: '
      f'{average_minutes:.2f} minutes')

# Length of each line (pandas table)
edge_table = pd.DataFrame(
    [(data['line'], data['km'], data['miles'], data['minutes'])
     for a, b, data in MyGraph.edges(data=True)],
    columns=['Line', 'Kilometres', 'Miles', 'Minutes'])
line_summary = edge_table.groupby('Line').agg(
    Stations=('Kilometres', 'count'),
    Kilometres=('Kilometres', 'sum'),
    Miles=('Miles', 'sum'),
    Minutes=('Minutes', 'sum'))
line_summary['Stations'] = line_summary['Stations'] + 1
line_summary = line_summary.round(2)
print()
print('Length and estimated end-to-end travel time of each line')
print(line_summary.to_string())

# Top 5 most important stations
centrality_table = pd.DataFrame(
    {'Betweenness centrality': pd.Series(centrality)}).round(3)
centrality_table = centrality_table.sort_values('Betweenness centrality',
                                                ascending=False)
print()
print('Top 5 stations by betweenness centrality')
print(centrality_table.head(5).to_string())

# ---------------------------------------------------------------------------
# Extra - bar chart of the length of each line
# ---------------------------------------------------------------------------
if unit == 'km':
    column, unit_label = 'Kilometres', 'km'
else:
    column, unit_label = 'Miles', 'mi'
line_names = list(line_summary.index)
bar_colours = [LINES[line] for line in line_names]

fig2, ax2 = plt.subplots(figsize=(10, 6))
bars = ax2.bar(line_names, line_summary[column], color=bar_colours)
for bar, line in zip(bars, line_names):
    ax2.text(bar.get_x() + bar.get_width() / 2, bar.get_height(),
             f"{line_summary.loc[line, column]:.1f} {unit_label}\n"
             f"{line_summary.loc[line, 'Minutes']:.1f} min",
             ha='center', va='bottom', fontsize=10)
ax2.set_ylabel(f'Length of the line ({unit_label})')
ax2.set_title('Length and estimated end-to-end travel time of each line')
ax2.set_ylim(0, line_summary[column].max() * 1.25)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)
plt.tight_layout()
plt.show()
