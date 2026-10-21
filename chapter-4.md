Chapter 4 : Searching and Planning
State Spaces and Search Problem, Traversals, Breath First Search and Depth First Search

Chpater 4.1 : State Spaces and Search Problem
In order to create a rational planning agent, we need a way to mathematically express the given environment in which the agent will exist. 
To do this, we must formally express a search problem -- given our agent’s current state.
[Search Problem Diagram Source](./assets/search-problem-diagram.md)
```mermaid
flowchart TD
    SP["**Search Problem**"]:::core
    SS["State Space<br/>Set of all possible states<br/>in the world"]:::elem
    ACT["Actions<br/>Set of actions available<br/>in each state"]:::elem
    TM["Transition Model<br/>Returns the next state given<br/>a state and an action"]:::elem
    AC["Action Cost<br/>Cost incurred when moving<br/>from one state to another"]:::elem
    START["Start State<br/>State where the agent<br/>initially exists"]:::elem
    GT["Goal Test<br/>Function that takes a state<br/>and returns true if it is a goal"]:::elem
    DONE["Solution Path"]:::result

    SP --> SS
    SP --> ACT
    SP --> TM
    SP --> AC
    SP --> START
    SP --> GT

    START -->|"current state s"| ACT
    ACT -->|"pick one action a"| TM
    TM -->|"generate new state s'"| GT
    TM -->|"compute cost(s,a,s')"| AC
    GT -->|"not goal: continue"| ACT
    GT -->|"goal: solution found"| DONE

    classDef core fill:#dbeafe,stroke:#1e40af,color:#1e3a8a
    classDef elem fill:#f0fdf4,stroke:#15803d,color:#14532d
    classDef result fill:#fef9c3,stroke:#a16207,color:#713f12

    
1）Chapter 4.1 Search Problem : https://inst.eecs.berkeley.edu/~cs188/textbook/search/state.html
