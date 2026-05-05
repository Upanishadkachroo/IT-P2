#include<bits/stdc++.h>
using namespace std;

bool dls(int node, int goal, int depth, vector<vector<int>> &graph){
    if(node == goal) return true;
    if(depth == 0) return false;

    for(int neighbor : graph[node]){
        if(dls(neighbor, goal, depth - 1, graph)){
            return true;
        }
    }
    return false;
}

void iddfs(int start, int goal, vector<vector<int>>&graph, int maxdepth){
    for(int i=0; i<=maxdepth; i++){
        if(dls(start, goal, i, graph)){
            cout<<"Found at depth"<<i<<endl;
            return;
        }
    }
    cout<<"Not found"<<endl;
}

int main(){
    int n=5;
    vector<vector<int>> graph(n);

    graph[0]={1, 2, 3};
    graph[1]={3};
    graph[2]={4};

    iddfs(0, 4, graph, 3);
}