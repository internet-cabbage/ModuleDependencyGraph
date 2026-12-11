import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import textwrap

fig = plt.figure(figsize=(10,8))
ax = fig.add_subplot(1,1,1)

class module:
    def __init__(self,name,year,credits,semester,prereqs):
        self.name = name
        self.year = year
        self.credits = credits
        self.semester = semester
        self.prereqs = prereqs

modules = [
    ('PH12002', {'label': 'Foundations of Physics 1',               'year': 1, 'prereqs':[]}),
    ('PH12003', {'label': 'Mathematics for Physics 1',              'year': 1, 'prereqs':[]}),
    ('PH12004', {'label': 'Physics Skills 1',                       'year': 1, 'prereqs':[]}),
    ('PH12005', {'label': 'Dynamics and Astrophysics',              'year': 1, 'prereqs':[]}),
    ('PH12032', {'label': 'Year 1 Formative Assessment',            'year': 1, 'prereqs':[]}),
    ('PH22006', {'label': 'Foundations of Physics 2',               'year': 2,  'prereqs':[]}),
    ('PH22010', {'label': 'Mathematics for Physics 2',              'year': 2,  'prereqs':[]}),
    ('PH22039', {'label': 'Year 2 Formative Assessment',            'year': 2,  'prereqs':[]}),
    ('PH22009', {'label': 'Further Physics:',                       'year': 2,  'prereqs':[]}),
    ('PH22007', {'label': 'Physics Skills 2',                       'year': 2,  'prereqs':[]}),
    ('PH22011', {'label': 'Techniques for Theoretical Physics',     'year': 2,  'prereqs':['PH22006','PH22010']}),
    ('PH22034', {'label': 'Further Astrophysics',                   'year': 2,  'prereqs':['PH22009']}),
    ('PH22035', {'label': 'Material Physics',                       'year': 2,  'prereqs':['PH22006']}),
    ('PH32040', {'label': 'Communicating Physics Project',          'year': 3,  'prereqs':[]}),
    ('PH32048', {'label': 'Final Year Project',                     'year': 3,  'prereqs':[]}),
    ('PH32049', {'label': 'Industry Team Project',                  'year': 3,  'prereqs':[]}),
    ('PH32043', {'label': 'Computational Physics',                  'year': 3,  'prereqs':['PH22007']}),
    ('PH32044', {'label': 'Contemporary Physics',                   'year': 3,  'prereqs':['PH22006']}),
    ('PH32045', {'label': 'Data Analysis for Astrophysics',         'year': 3,  'prereqs':['PH22009','PH12004']}),
]

# Year-color map
yearColours = {
    1: 'green',
    2: 'orange',
    3: 'red'
}

# Produce edges

edges = []
for name, attributes in modules:
    for prereq in attributes['prereqs']:
        edges.append((name,prereq))



graph = nx.DiGraph()
graph.add_edges_from(edges)
graph.add_nodes_from(modules)

# Produce boxes

for name, attributes in graph.nodes(data=True):
    colour = yearColours[attributes['year']]        # Turn year into colours
    text = textwrap.fill(attributes['label'],width=15)
    attributes['label'] = {'label': text,'bbox': {'boxstyle': 'round', 'fc': colour}}
    # If the module has any prereqs in the current year, this nudges the box to the left
    leftNudge = 0.0
    for prereq in attributes['prereqs']:
        prereqNodes = graph.nodes[prereq]
        if prereqNodes['year'] == attributes['year']:
            leftNudge += 0.33
    attributes['column'] = attributes['year'] + leftNudge


# Edit graph data to give column values




# Sort years into columns

nx.multipartite_layout(graph, subset_key='column', store_pos_as='pos')



nx.display(graph)
plt.show()