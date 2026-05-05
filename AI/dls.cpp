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

int main(){
    int n=5;
    vector<vector<int>> graph(n);

    graph[0]={1, 2, 3};
    graph[1]={3};
    graph[2]={4};

    if(dls(0, 4, 2, graph)){
        cout<<"Found"<<endl;
    }
    else{
        cout<<"not found"<<endl;
    }
}