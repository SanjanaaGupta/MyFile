Q.1 Design a simple linear neural network model

print("Enter the inputs")
inputs = []
for i in range(0, n): ele = float(input()) inputs.append(ele)
print(inputs)
print("Enter the weights") weights = []
for i in range(0, n): ele = float(input())
weights.append(ele) print(weights)
print("The net input can be calculated as Yin = x1w1 + x2w2 + x3w3") Yin = []
for i in range(0, n): Yin.append(inputs[i]*weights[i])
print(round(sum(Yin),3)) 



















Q.2 Calculate the output of neural net using both binary and bipolar sigmoidal function

n = int(input("Enter number of elements : ")) print("Enter the inputs")
inputs = []
for i in range(0, n): ele = float(input()) inputs.append(ele)
print(inputs)
print("Enter the weights") weights = []
for i in range(0, n): ele = float(input())
weights.append(ele) print(weights)
bias=fIoat(input("Enter Bias Value :"))
print("The net input can be calculated as Yin = x1w1 + x2w2 + x3w3") Yin = []
for i in range(0, n): Yin.append(inputs[i]”weights[i])
print(round((sum(Yin)+bias),3)) 


















Q.3 Generate AND/NOT function using McCulloch-Pitts neural net

num=int(input("Enter no.of input :"))
wi=i
w2=1
xi'[]
x2=[]
for i in range(num): e1e1=int(input("x1= ")) e1e2=int(input("x2= ")) x1.append(e1e1) x2.append(e1e2)
nm1*w1 m=x2*w2 yin=[]
for i in range(num): yin.append(n[i]+m[i])
print("Y-IN :",yin) yin=[]
for i in range(num): yin.append(n[i]-m[i])
print("After assuming one weight as excitatory and the other as inhibitory Y- IN :",yin)
for i in range(num): if(yin[i]>=1):
e1e=1 Y.append(ele)
if(yin[i]<1): e1e=0 Y.append(ele)
print("Y :",Y) 






















Q.4 Generate XOR function using McCulloch-Pitts neural net

import numpy as np print('Enter weights:')
w11 = int(input('Weight w11=')) w12 = int(input('Weight w12=')) w21 = int(input('Weight w21=')) w22 = int(input('Weight w22=')) v1 = int(input('Weight v1='))
v2 = int(input('Weight v2=')) print('Enter Threshold Value') theta = int(input('Theta='))
x1 = np.array([0, 0, 1, 1])
x2 = np.array([0, 1, 0, 1])
z = np.array([0, 1, 1, 0])
con = 1
y1 = np.zeros(4) y2 = np.zeros(4) y = np.zeros(4) while con == 1:
zinl = x1 * w11 + x2 * w21 zin2 = x1 * w12 + x2 * w22 print("z1:", zin1)
print("z2:", zin2) for i in range(4):
y1[i] = 1 if zin1[i] >= theta else 0 y2[i] = 1 if zin2[i] >= theta else 0
yin = y1 * v1 + y2 * v2 for i in range(4):
y[i] = 1 if yin[i] >= theta else 0 print("yin:", yin)
print('Output of Net:') y = y.astype(int) print("y:", y)
print("z:", z)
if np.array equal(y, z): con = 0
else:
print("Net is not learning; enter another set of weights and Threshold value.") w11 = int(input("Weight w11="))
w12 = int(input("Weight w12=")) w21 = int(input("Weight w21=")) w22 = int(input("Weight w22=")) v1 = int(input("Weight v1="))
v2 = int(input("Weight v2=")) theta = int(input("Theta="))
print("McCulloch-Pitts Net for XOR function") print("Weights of Neuron Z1:", w11, w21) print("Weights of Neuron Z2:", w12, w22) print("Weights of Neuron Y:", v1, v2) print("Threshold value:", theta)




















Q.5 Write a program to implement Hebb's rule.
 
import numpy as np
x1 = np.array([1, 1, 1, -1, 1, -1, 1, 1, 1])
x2 = np.array([1, 1, 1, 1, -1, 1, 1, 1, 1])
y = np.array([1, -1]) wtold = np.zeros(9) wtnew = np.zeros(9) b = 0
print("First input with target = 1") for i in range(9):
wto1d[i] = wtold[i] + x1[i] * y[0] wtnew = wtold
b = b + y[0]
print("Updated weights:", wtnew) print("Bias value:", b)
print("\nSecond input with target = -1") for i in range(9):
wtnew[i] = wto1d[i] + x2[i] * y[1] b = b + y[1]
print("Updated weights:", wtnew) print("Bias value:", b)

























Q.6 Write a program to implement of delta rule

import numpy as np
x = np.array([float(input("Initial input: ")) for	in range(3)]) weights = np.array([float(input("Initial weight: ")) for	in range(3)])
desired = np.array([float(input("Desired output: ")) for	in range(3)]) a = float(input("Enter learning rate: "))
actual = x * weights
print("Initial actual output:", actual) while not np.array equal(desired, actual):
weights += a * (desired - actual) actual = x * weights print("Updated weights:", weights)
print("Updated actual output:", actual) print("*" * 30)
print("Final output") print("Corrected weights:", weights) print("Final actual output:", actual)




















Q.7 Write a program for Back Propagation Algorithm

import numpy as np import math
np.set	rintoptions(precision=2) v1 = np.array([0.6, 0.3])
v2 = np.array([-0.1, 0.4])
w = np.array([-0.2, 0.4, 0.1])
b1 = 0.3
b2 = 0.5
x1 = 0
x2 = 1
alpha = 0.25
zinl = round(b1 + x1 * v1[0] + x2 * v2[0], 4) print("Net input to z1 layer (zinl):", round(zin1, 3)) zin2 = round(b2 + x1 * v1[1] + x2 * v2[1], 4) print("Net input to z2 layer (zin2):", round(zin2, 4)) z1 = 1 / (1 + math.exp(-zin1))
z1 = round(z1, 4)
z2 = 1 / (1 + math.exp(-zin2)) z2 = round(z2, 4) print("Output z1:", z1) print("Output z2:", z2)
yin = w[0] + z1 * w[1] + z2 * w[2] print("Net input to output layer (yin):", yin) y = 1 / (1 + math.exp(-yin))
print("Output y:", y) fyin = y * (1 - y)
dk = (1 - y) * fyin print("dk:", dk)
dw1 = alpha * dk * z1 dw2 = alpha * dk * z2 dw0 = alpha * dk
print("Weight changes for output layer:") print("dw1:", dw1)
print("dw2:", dw2)
print("dw0:", dw0) dinl = dk * w[1] din2 = dk * w[2]
print("Error in delta for hidden layer:") print("dinl:", din1)
print("din2:", din2) fzinl = z1 * (1 - z1) fzin2 = z2 * (1 - z2) d1 = dinl * fzin1 d2 = din2 * fzin2 print("d1:", d1)
print("d2:", d2)
dv11 = alpha * d1 * x1 dv21 = alpha * d1 * x2 dv01 = alpha * d1 dv12 = alpha * d2 * x1 dv22 = alpha * d2 * x2 dv02 = alpha * d2
print("Weight changes for hidden layer:") print("dv11:", dv11)
print("dv21:", dv21)
print("dv01:", dv01)
print("dv12:", dv12)
print("dv22:", dv22)
print("dv02:", dv02) v1[0] = v1[0] + dv11 v1[1] = v1[1] + dv12 v2[0] = v2[0] + dv21 v2[1] = v2[1] + dv22
w[1] = w[1] + dw1
w[2] = w[2] + dw2
w[0] = w[0] + dw0 b1 = b1 + dv01
b2 = b2 + dv02
print("Final weights and biases:") print("Updated weights v1:", v1) print("Updated weights v2:", v2) print("Updated weights w:", w) print("Updated biases b1:", b1, " b2:", b2)



















Q.8 Write a Program For Error Back Propagation Algorithm (Ebpa) Learning 

import math a0 = -1
t = - l
w10 = float(input("Enter weight for the first network: ")) b10 = float(input("Enter bias for the first network: "))
w20 = float(input("Enter weight for the second network: ")) b20 = float(input("Enter bias for the second network: "))
c = float(input("Enter learning coefficient: ")) n1 = w10 * c + b10
a1 = math.tanh(n1) n2 = w20 * a1 + b20 a2 = math.tanh(n2)
e = t - a2
s2 = -2 * (1 - a2 * a2) * e
s1 = (1 - a1 * a1) * w20 * s2 w21 = w20 - (c * s2 * a1) w11 = w10 - (c * s1 * a0) b21 = b20 - (c * s2)
b11 = b10 - (c * s1)
print("The updated weight of the first network (w11) =", w11) print("The updated weight of the second network (w21) =", w21) print("The updated bias of the first network (b11) =", b11) print("The updated bias of the second network (b21) =", b21)
















Q.9 Write a program for Hopfield Network

import numpy as np class HopfieldNetwork:
def	init	(self, num neurons): self.num neurons = num neurons
self.weights = np.zeros((num neurons, num neurons)) def train(self, patterns):
for pattern in patterns:
pattern = pattern.reshape(self.num neurons, 1) self.weights += np.dot(pattern, pattern.T)
np.fi1l diagonal(self.weights, 0)
def recall(self, pattern, max iterations=10): pattern = pattern.copy()
for	in range(max iterations):
for i in range(self.num neurons):
net input = np.dot(self.weights[i], pattern) pattern[i] = 1 if net input >= 0 else -1
return pattern patterns = np.array([
[1, -1, 1, -1],
[-1,1, -1, lb,
hopfield net = Hopfie1dNetwork(num neurons=patterns.shape[1]) hopfield net.train(patterns)
test	attern = np.array([1, -1, -1, -1])
recalled	attern = hopfield net.recall(test	attern)
print("Original pattern:", test	attern) print("Recalled pattern:", recalled	attern)














Q.10 Write a program for Radial Basis function

import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import mean squared error np.random.seed(0)
X = np.random.rand(100, 2)
y = np.sin(X[:, 0]) + np.cos(X[:, 1])
def rbf(x, center, sigma=0.5):
return np.exp(-np.lina1g.norm(x - center) ** 2 / (2 * sigma ** 2))
kmeans = KMeans(n clusters=10).fit(X) centers = kmeans.c1uster centers
R = np.array([[rbf(x, center) for center in centers] for x in X]) W = np.dot(np.1inalg.pinv(R), y)
def rbf network(X, centers, W, sigma=0.5):
R = np.array([[rbf(x, center, sigma) for center in centers] for x in X]) return np.dot(R, W)
y	red = rbf network(X, centers, W) mse = mean squared error(y, y	red) print(f'Mean Squared Error: {mse}")



















Q.11 Self-Organizing Maps

from minisom import MiniSom import matp1ot1ib.pyp1ot as plt data = [
[0.80, 0.30, 0.22, 0.03],
[0.82, 0.50, 0.23, 0.03],
[0.80, 0.54, 0.22, 0.03],
[0.80, 0.53, 0.26, 0.03],
[0.79, 0.56, 0.22, 0.03],
[0.75, 0.60, 0.25, 0.03],
[0.77, 0.59, 0.22, 0.03]
som = MiniSom(6, 6, 4, sigma=0.3, learning rate=0.5) som.train random(data, 100)
plt.imshow(som.distance map()) p1t.show()






















Q.12 Adaptive resonance theory

import numpy as np 
class ART1:
def	init	(self, num features, num categories, vigilance=0.75): self.vigilance = vigilance
se1f.weights = np.ones((num categories, num features)) def train(self, data):
for sample in data:
activations = np.dot(self.weights, sample) category = np.argmax(activations)
if self. vigilance test(sample, category):
self.weights[category] = np.minimum(self.weights[category], sample) def	vigilance test(self, sample, category):
return	np.dot(self.weights[category],	sample)	/	np.sum(sample)	>= self.vigilance
def predict(self, sample):
activations = np.dot(self.weights, sample) category = np.argmax(activations)
return category if self. vigilance test(sample, category) else None data = np.array([[1, 1, 0, 0], [1, 0, 1, 0], [0, 0, 1, 1]])
artl = ART1(num features=data.shape[1], num categories=3, vigi1ance=0.75) artl.train(data)
test sample = np.array([1, 0, 1, 0])
print("Data Belongs to cat :", artl.predict(test sample)) 



















Q.13 Line Separation

import numpy as np
import matp1ot1ib.pyp1ot as plt
 
def create distance function(a, b, c): def distance(x, y):
nom = a * x + b * y + c if nom == 0:
pos = 0
elif(nom < 0 and b < 0) or (nom > 0 and b > 0): pos = -1
else:
pos = 1
return (np.abs(nom) / np.sqrt(a ** 2 + b ** 2), pos) return distance
points = [(3.5, 1.8), (1.1, 3.9)]
fig, ax = p1t.subplots() ax.set xlabel("Sweetness") ax.set	label("Sourness") ax.set xlim([-1, 6])
ax.set	1im([-1, 8])
for index, (x, y) in enumerate(points):
color = "orange" if index == 0 else "yellow" ax.plot(x, y, "o", coloi=co1or, markersize=10)
X = np.arange(-0.5, 5, 0.1)
step = 0.05
for x in np.arange(0, 1 + step, step): slope = np.tan(np.arccos(x))
dist4linel = create distance function(slope, -1, 0)
Y = slope * X
results = [dist4line1(*point) for point in points] 
if results[0][1] != results[1][1]:
ax.p1ot(X, Y, "g-", label="Decision Boundary") 
else:
ax.p1ot(X, Y, "r-", 1abel="Decision Boundary") p1t.show()
plt.show()
























Q.14 Hopfield Network model of associative memory

import numpy as np
import matp1ot1ib.pyp1ot as plt class HopfieldNetwork:
def init (self, n): self.n = n
se1f.weights = np.zeros((n, n)) self.neurons = np.zeros(n)
def train(self, patterns):
num atterns = 1en(patterns) for p in patterns:
p = 2 * p - 1
se1f.weights += np.outer(p, p) np.fill diagonal(self.weights, 0)
def recall(self, input attern, steps=5): input attern = 2 * input attern - 1 self.neurons = input  attern
for in range(steps): for i in range(self.n):
summation = np.dot(self.weights[i], se1f.neurons) self.neurons[i] = 1 if summation > 0 else -1
return (self.neurons + 1) // 2
patternl = np.array([1, 1, 1])
patternl = np.array([1, 0, 1]) hopfield net = Hopfie1dNetwork(3)
hopfield net.train([patternl, patternl]) noisy input = np.array([1, 0, 1])
recalled output = hopfield net.recall(noisy input) print("Noisy Input Pattern: ", noisy input) print("Recalled Pattern: ", recalled output) plt.figure(figsize=(8, 4))
pit.subp1ot(1, 2, 1)
plt.title("Original Pattern 2")
plt.imshow(pattern2.reshape(1, 3), cmap='binary', aspect='auto') plt.subp1ot(1, 2, 2)
p1t.title("Recalled Pattern")
pit.imshow(recalled output.reshape(1, 3), cmap='binary', aspect='auto') p1t.show()
















Q.15 Membership and Identity operators in, not in.

def overlapping(1ist1, list2):
c = 0
d = 0
for i in listl: c +— 1
for i in list2: d += 1
for i in range(0, c): for j in range(0, d):
if listl[i] == 1ist2[j]: return 1
return 0
listl = [1, 2, 3, 4, 5]
list2 = [6, 7, 8, 9]
if overlapping(list1, list2): print("overlapping")
else:
print("not overlapping") 




















Q.16 Membership and Identity Operators is, is not

x = 5
if(type(x) is int): print("true")
else:
print("false") x = 5.2
if(type(x) is not int): print("true")
else:
print("false") 




























Q.17 Find the ratios using fuzzy logic

from fuzzywuzzy import fuzz from fuzzywuzzy import process s1 = "I love fuzzysforfuzzys"
s2 = "I am loving fuzzysforfuzzys" print("FuzzyWuzzy Ratio:", fuzz.ratio(s1, s2))
print("FuzzyWuzzy Partial Ratio: ", fuzz.partial ratio(s1, s2)) print("FuzzyWuzzy Token Sort Ratio: ", fuzz.token sort ratio(s1, s2)) print("FuzzyWuzzy Token Set Ratio: ", fuzz.token set ratio(s1, s2)) print("FuzzyWuzzy WRatio: ", fuzz.WRatio(s1, s2), '\n\n')
query = 'fuzzys for fuzzys'
choices = ['fuzzy for fuzzy', 'fuzzy fuzzy', 'g. for fuzzys'] print("List of ratios: ")
print(process.extract(query, choices), '\n')
print("Best among the above list: ", process.extractOne(query, choices)) 






















Q.18 Solve Tipping Problem using fuzzy logic

#pip install scikit-fuzzy
from fuzzywuzzy import fuzz from fuzzywuzzy import process s1 = "I love fuzzysforfuzzys"
s2 = "I am loving fuzzysforfuzzys" print("FuzzyWuzzy Ratio:", fuzz.ratio(s1, s2))
print("FuzzyWuzzy Partial Ratio: ", fuzz.partial ratio(s1, s2)) print("FuzzyWuzzy Token Sort Ratio: ", fuzz.token sort ratio(s1, s2)) print("FuzzyWuzzy Token Set Ratio: ", fuzz.token set ratio(s1, s2)) print("FuzzyWuzzy WRatio: ", fuzz.WRatio(s1, s2), '\n\n')
query = 'fuzzys for fuzzys'
choices = ['fuzzy for fuzzy', 'fuzzy fuzzy', 'g. for fuzzys'] print("List of ratios: ")
print(process.extract(query, choices), '\n')
print("Best among the above list: ", process.extractOne(query, choices)) 




















Q.19 Implementation of simple genetic algorithm

import random
POPULATION SIZE = 100
GENES = "'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOP QRSTUVWXYZ 1234567890, .-;: !"#%&/()=?@${[]}"'
TARGET = "SANJEEV"
class Individual:
def	init	(self, chromosome): self.chromosome = chromosome self.fitness = self.cal fitness()
@classmethod
def mutated genes(c1s):
return random.choice(GENES) @classmethod
def create gnome(cis):
return [c1s.mutated genes() for	in range(1en(TARGET))] def mate(self, partner):
child chromosome	=	[gp1	if	random.random()	<	0.45	else	gp2	if random.random() < 0.90 else self.mutated genes()
for gp1, gp2 in zip(self.chromosome, partner.chromosome)] return Individual(child chromosome)
defcal fitness(self):
return sum(1 for gs, gt in zip(self.chromosome, TARGET) if gs != gt) def main():
generation = 1
population	[Individual(Individual.create gnome())	for	in
range(POPULATION SIZE)]
while True:
population = sorted(population, key=1ambda x: x.fitness) if population[0].fitness == 0:
break
next gen = population[:10] # Elitism: keep top 10%
next gen	+=
[random.choice(population[:50]).mate(random.choice(population[:50])) for	in range(90)]
population = next gen
print(f'Generation:	(generation}\tString: (".join(population[0].chromosome)}\tFitness: (population[0].fitness}")
generation += 1
print(f'Generation:	(generation}\tString:
{".join(population[0].chromosome)}\tFitness: (population[0].fitness}") if enamel	'	main	':
main()















Q.20 Create two classes: City and Fitness using Genetic algorithm

import numpy as np
import random, operator, pandas as pd, matp1ot1ib.pyp1ot as plt class City:
def	init	(self, x, y): self.x, self.y = x, y
def distance(self, city):
return np.sqrt((self.x - city.x) ** 2 + (self.y - city.y) ** 2) def	repr	(self):
return fi'((self.x},{self.y})" class Fitness:
def	init	(self, route):
se1f.route, self.distance, self.fitness = route, 0, 0.0 def routeDistance(self):
if self.distance == 0:
self.distance	=	sum(self.route[i].distance(self.route[i+1	if	i+1	< len(self.route) else 0]) for i in range(len(self.route)))
return self.distance def routeFitness(self):
if self.fitness == 0:
self.fitness = 1 / float(self.routeDistance()) return self.fitness
defcreateRoute(cityList):
return random.sample(cityList, 1en(cityList)) def initia1Population(popSize, cityList):
return [createRoute(cityList) for	in range(popSize)] def rankRoutes(population):
return	sorted({i:	Fitness(route).routeFitness()	for	i,	route	in enumerate(population)}.items(), key=operator.itemgetter(1), reverse=True)
def selection(popRanked, elitesize):
df= pd.DataFrame(np.array(popRanked), columns=["Index","Fitness"]) df['cum sum'],	df['cum	erc']	df.Fitness.cumsum(),
l00*df.Fitness.cumsum()/df.Fitness.sum()
selectionResults = [popRanked[i][0] for i in range(eliteSize)] for	in range(1en(popRanked) - elitesize):
pick = 100*random.random() for i in range(1en(popRanked)):
if pick <= df.iat[i,3]: selectionResults.append(popRanked[i][0]) break
return selectionResults
def matingPoo1(population, selectionResults): return [population[i] for i in selectionResults]
defbreed(parent1, parent2):
geneA, geneB	= sorted([int(random.random() * 1en(parent1))	for	in range(2)])
return parent1[geneA:geneB] + [gene for gene in parent2 if gene not in parentl[geneA:geneB]]
defbreedPopu1ation(matingpool, elitesize):
pool,	children	=	random.sample(matingpool,	len(matingpool)), matingpoo1[:e1iteSize]
children	+=	[breed(pool[i],	pool[len(matingpoo1)-i-1])	for	i	in range(len(matingpool) - elitesize)]
return children
def mutate(individual, mutationRate): for i in range(1en(individual)):
if random.random() < mutationRate:
swapWith = int(random.random() * len(individual))
individual[i],	individual[swapWith]	individual[swapWith], individual[i]
return individual
def mutatePopu1ation(population, mutationRate):
return [mutate(ind, mutationRate) for ind in population] def nextGeneration(currentGen, elitesize, mutationRate):
ranked = rankRoutes(currentGen) selectionResults = selection(ranked, elitesize)
matingpool = matingPoo1(currentGen, selectionResults) children = breedPopu1ation(matingpool, elitesize) return mutatePopulation(children, mutationRate)
def geneticAlgorithm(population, popsize, elitesize, mutationRate, generations): pop = initia1Population(popSize, population)
print("Initial distance:", 1 / rankRoutes(pop)[0][1]) for	in range(generations):
pop = nextGeneration(pop, elitesize, mutationRate) print("Final distance:", 1 / rankRoutes(pop)[0][l]) return pop[rankRoutes(pop)[0][0]]
def	geneticA1gorithmPlot(population,	popsize,	elitesize,	mutationRate, generations):
pop = initia1Popu1ation(popSize, population) progress = [1 / rankRoutes(pop)[0][1]]
for	in range(generations):
pop = nextGeneration(pop, elitesize, mutationRate)
progress.append(1 / rankRoutes(pop)[0][1]) pit.plot(progress)
plt.y1abe1('Distance') plt.x1abe1('Generation') p1t.show()
if enamel == "	main	":
cityList = [City(x=int(random.random() * 200), y=int(random.random() *
200)) for	in range(25)]
geneticAlgorithmPlot(population=cityList,	popSize=100,	eliteSize=20, mutationRate=0.01, generations=500)
