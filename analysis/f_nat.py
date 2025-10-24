import mdtraj as md
import sys
import numpy as np
traj= md.load_pdb(sys.argv[1])
prot_res=[]
pep_res=[]
pair=[]
f = open("all_contact_within_5.dat","w")
for i in range(1,718):
    for j in range(1,718):
        if md.compute_contacts(traj, [[i,j]], scheme='closest-heavy')[0] <= np.array(0.5):
            prot_res.append(i+1)
            pep_res.append(j+1)
            pair.append([i,j])
            f.write( "{} CA {} CA\n".format(i+1, j+1))
print(set(prot_res))
print(set(pep_res))
print(len(pair), '=all_cont')
traj2= md.load_pdb(sys.argv[2])
dist = md.compute_contacts(traj2, pair, scheme='closest-heavy')
print(len(dist[1]))
dis=np.reshape(dist[0],(len(dist[1]),1))

dist_list=dis.tolist()
file = open("satisfied_contact_within_5.dat","w")
accpt=[]
for i in zip(pair, dist_list):
    j  = [val for sublist in i for val in sublist]

    if j[2] <= 0.5:
        accpt.append([j[0],j[1],j[2]])
        #file.write('%d %d\n'%(j[0], j[1]))
        file.write( "{} CA {} CA {}\n".format(j[0]+1, j[1]+1,float(j[2])))
print(len(accpt), '=satisfied')
print((len(accpt)/len(pair))*100, '=f_nat @ 100 ns')
