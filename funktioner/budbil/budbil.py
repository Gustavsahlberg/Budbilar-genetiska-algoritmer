import random
import csv
from ..data.png import save_img,save_fitness_curve_png
import numpy as np
import json
paket_lista = []


POPULATION_SIZE = 1000 

#sätt stopkriterium
STOP_K = 25

GENES = [-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

with open("TestData1.csv") as f:
    data = csv.reader(f)
    next(data)  
    for row in data:
        paket_lista.append({
            "id": int(row[0]),
            "vikt": float(row[1]),
            "fortjanst": int(row[2]),
            "deadline": int(row[3]),
            "volym": float(row[4])
        })

# efter att paket_lista är klar
vikt = np.array([p["vikt"] for p in paket_lista])
volym = np.array([p["volym"] for p in paket_lista])
fortjanst = np.array([p["fortjanst"] for p in paket_lista])
deadline = np.array([p["deadline"] for p in paket_lista])

deadline_straff = np.where(deadline < 0, (-deadline) ** 2, 0)

Total_straffavgift = -deadline_straff.sum()
total_antal_paket = len(paket_lista)
maxfortjanst = int(fortjanst.sum())
maxvikt = float(vikt.sum())
maxvolym = float(volym.sum())


class Individual:
    def __init__(self, chromosome):
        self.chromosome = chromosome
        self.fitness = self.cal_fitness()


    @classmethod
    def mutated_genes(self):
        '''
        create random genes for mutation    
        '''
        global GENES
        gene = random.choice(GENES)
        return gene

    @classmethod
    def create_gnome(self):
        '''
        create chromosome or string of genes
        '''
        global paket_lista
        gnome_len = len(paket_lista)
        return [self.mutated_genes() for _ in range(gnome_len)]



    def mate(self, par2):
        '''
        Perform mating and produce new offspring
        '''

        # chromosome for offspring
        child_chromosome = []
        for gp1, gp2 in zip(self.chromosome, par2.chromosome):    

            # random probability  
            prob = random.random()

            # if prob is less than 0.47, insert gene
            # from parent 1 
            if prob < 0.47:
                child_chromosome.append(gp1)

            # if prob is between 0.47 and 0.94, insert
            # gene from parent 2
            elif prob < 0.94:
                child_chromosome.append(gp2)

            # otherwise insert random gene(mutate), 
            # for maintaining diversity
            else:
                child_chromosome.append(self.mutated_genes())

        # create new Individual(offspring) using 
        # generated chromosome for offspring
        return Individual(child_chromosome)


    def cal_fitness(self):
        '''
        Calculate fitness score, it is the number of
        characters in string which differ from target
        string.
        '''
        chrom = np.asarray(self.chromosome)
        i_bil = chrom >= 0
        bilar = chrom[i_bil]

        
        vikt_sum = np.bincount(bilar, weights=vikt[i_bil])
        volym_sum = np.bincount(bilar, weights=volym[i_bil])
        

        profit_eff = fortjanst - deadline_straff
        profit_sum = np.bincount(bilar, weights=profit_eff[i_bil])
        
        over_weight = np.maximum(0, vikt_sum - 800.0).sum()
        over_volume = np.maximum(0, volym_sum - 1000.0).sum()
        
        total_profit = profit_sum.sum()
        fitness = -total_profit + 1_000_000 * (over_weight + over_volume)



        return fitness




# Driver code
def package():  
    global POPULATION_SIZE
    global STOP_K
    #current generation
    generation = 1
    MAX_GENERATIONS = 1500
    NO_IMPROVE = 0
    Stop = False
    utvekling_generationer = []

    population = []

    # create initial population
    for _ in range(POPULATION_SIZE):
                gnome = Individual.create_gnome()
                population.append(Individual(gnome))

    for generation in range(1, MAX_GENERATIONS + 1):

        # sort the population in increasing order of fitness score
        population = sorted(population, key = lambda x:x.fitness)

        # if the individual having lowest fitness score ie. 
        # 0 then we know that we have reached to the target
        # and break the loop
        print(f"Gen{generation} Bästa fitness{population[0].fitness}")
        best = population[0]
        current_best = best.fitness
        utvekling_generationer.append({"generation": generation, "fitness": current_best})
        if generation == 1:
            prev_best = current_best

        # förbättring = lägre fitness (mer negativt)
        if current_best < prev_best:
            prev_best = current_best
            NO_IMPROVE = 0
        else:
            NO_IMPROVE += 1
            print(f"No improve for {NO_IMPROVE} generations")

            if NO_IMPROVE >= STOP_K:
                print("Stopping early (no improvement).")
                Stop = True
        if generation == MAX_GENERATIONS:
            Stop = True
        vikt_per_bil = {i: 0.0 for i in range(10)}
        volym_per_bil = {i: 0.0 for i in range(10)}
        profit_per_bil = {i: 0 for i in range(10)}
        antal_per_bil = {i: 0 for i in range(10)}
        
        for i, bil in enumerate(best.chromosome):
            if bil == -1:
                continue
            paket = paket_lista[i]
            vikt_per_bil[bil] += paket["vikt"]
            volym_per_bil[bil] += paket["volym"]
            profit_per_bil[bil] += paket["fortjanst"]
            antal_per_bil[bil] += 1
        


        # Otherwise generate new offsprings for new generation
        new_generation = []

        # Perform Elitism, that mean 10% of fittest population
        # goes to the next generation
        s = int((10*POPULATION_SIZE)/100)
        new_generation.extend(population[:s])

        # From 50% of fittest population, Individuals 
        # will mate to produce offspring
        s = int((90*POPULATION_SIZE)/100)
        for _ in range(s):
            parent1 = random.choice(population[:50])
            parent2 = random.choice(population[:50])
            child = parent1.mate(parent2)
            new_generation.append(child)

        population = new_generation

        generation += 1
        if Stop:
            save_fitness_curve_png(utvekling_generationer)
            chrom = np.asarray(best.chromosome)
            i_bil = chrom >= 0
            i_lager = (chrom == -1)

            straff_lager = deadline_straff[i_lager].sum()
            straff_bilar = deadline_straff[i_bil].sum()

            bil_dict = {}
            for b in range(10):
                bil_dict[f"{b}"] = {
                    "vikt": vikt_per_bil[b],
                    "volym": volym_per_bil[b], 
                    "profit": profit_per_bil[b],
                    "antal": antal_per_bil[b]
                }
                save_img(vikt_per_bil[b],800,f"vikt_bil_{b}","kg")
                save_img(volym_per_bil[b],1000,f"volym_bil_{b}","m³")

                print(f"Bil {b}:  paket={antal_per_bil[b]}  vikt={vikt_per_bil[b]:.1f}  volym={volym_per_bil[b]:.1f}  förtjänst={profit_per_bil[b]}")
            print("Total förtjänst med straff =", current_best)
            with open("static/bilar/budbilstatus.json", "w", encoding="utf-8") as f:
                json.dump(bil_dict, f, indent=4)

            with open("static/bilar/fitness.json", "w", encoding="utf-8") as f:
                json.dump({
                    "fitness": best.fitness, 
                    "straff_lager": float(straff_lager),
                    "straff_bilar": float(straff_bilar)
                },
                f)
            har_bil = []
            ingen_bil = []
            for i, bil in enumerate(best.chromosome):
                paket = paket_lista[i]

                if bil == -1:
                    ingen_bil.append({
                        "id": paket["id"],
                        "vikt": paket["vikt"],
                        "fortjanst": paket["fortjanst"],
                        "deadline": paket["deadline"],
                        "volym": paket["volym"]
                    })
                else:
                    har_bil.append({
                        "id": paket["id"],
                        "bil": bil,  # vilken budbil den hamnade i
                        "vikt": paket["vikt"],
                        "fortjanst": paket["fortjanst"],
                        "deadline": paket["deadline"],
                        "volym": paket["volym"]
                    })

            with open("static/bilar/paket_med_bil.json", "w", encoding="utf-8") as f:
                json.dump(har_bil, f, ensure_ascii=False, indent=4)

            with open("static/bilar/paket_utan_bil.json", "w", encoding="utf-8") as f:
                json.dump(ingen_bil, f, ensure_ascii=False, indent=4)
            break

if __name__ == '__main__':
    package()

    