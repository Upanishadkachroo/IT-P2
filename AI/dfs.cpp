#include<bits/stdc++.h>
using namespace std;

void dfs(int node, vector<vector<int>> &graph, vector<bool> &vis){
    vis[node]=true;
    cout<<node<<" ";

    for(int neighbour : graph[node]){
        if(!vis[neighbour]){
            dfs(neighbour, graph, vis);
        }
    }
}

int main(){
    int n=5;
    vector<vector<int>> graph(n);
    vector<bool> vis(n, false);

    graph[0] = {1, 2};
    graph[1] = {3};
    graph[2] = {4};

    dfs(0, graph, vis);
}