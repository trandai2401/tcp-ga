import sys, random, time
sys.path.insert(0, sys.argv[1]); import networkx as nx
n=int(sys.argv[2]); hong=0; t=time.time()
for i in range(n):
    random.seed(i)   # moi vong mot trang thai ngau nhien khac nhau, lap lai duoc
    G=nx.karate_club_graph(); G.add_node("isolated")
    hong += {"isolated"} not in nx.community.infomap_communities(G)
print(f"{hong}/{n} lan hong = {hong/n:.2%}, {time.time()-t:.0f}s, networkx {nx.__version__} {nx.__file__}")
