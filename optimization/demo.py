"""Run the course search examples using reproducible synthetic inputs."""
import argparse,json,random,contextlib,io
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from . import genetic_tsp,particle_search,wolf_search,sine_search,beetle_search,polar_search

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--seed',type=int,default=42);parser.add_argument('--output',default='results/optimization');args=parser.parse_args()
    random.seed(args.seed);np.random.seed(args.seed)
    dest=Path(args.output);dest.mkdir(parents=True,exist_ok=True)
    cities=np.random.uniform(0,100,(12,2))
    ga=genetic_tsp.TSPGeneticAlgorithm(cities,40,6,.02,50)
    route,history=ga.evolve()
    summary={'seed':args.seed,'tsp_distance':float(ga.calculate_distance(route))}
    x,_=particle_search.pso_search(40,80,2,2,.6);summary['particle_quadratic']=float(particle_search.f(x))
    for name,func,params in [('wolf',wolf_search.grey_wolf_optimization,(-2,2,2,20,80)),('sine',sine_search.sca_algorithm,(20,80,-2,2,2)),('beetle',beetle_search.beetle_antennae_search_algorithm,(-2,2,2,80))]:
        point,value=func(*params);summary[name]={'point':list(point),'value':float(value)}
    with contextlib.redirect_stdout(io.StringIO()):point,value=polar_search.pbo_algorithm(2,20,30)
    summary['polar_experiment']={'point':point.tolist(),'value':float(value)}
    fig,ax=plt.subplots();ax.plot(history);ax.set(xlabel='Generation',ylabel='Distance',title='Genetic TSP exercise');fig.savefig(dest/'convergence.png');plt.close(fig)
    (dest/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8');print(json.dumps(summary))
if __name__=='__main__':main()
