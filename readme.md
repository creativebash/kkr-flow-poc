# Flow: Knowledge Representation & Reasoning (Proof of Concept)

This repository contains a proof of concept demonstrating the core principles of Knowledge Representation and Reasoning (KR&R) as envisioned for the **Flow** decentralized knowledge economy.

The goal of this POC is to show, in a simple and practical way, how Flow can transform isolated, user-contributed pieces of knowledge into a powerful, intelligent, and valuable network. We achieve this by building a **"Lagos Food & Restaurant Advisor."**

## Table of Contents

1. [Core Concepts](#core-concepts)
2. [The Proof of Concept: Lagos Food Advisor](#the-proof-of-concept-lagos-food-advisor)
   - [The Scenario](#the-scenario)
   - [The Technology Stack](#the-technology-stack)
3. [How it Works](#how-it-works)
   - [Step 1: The Ontology (The Shared Rulebook)](#step-1-the-ontology-the-shared-rulebook)
   - [Step 2: Decentralized Knowledge (User Contributions)](#step-2-decentralized-knowledge-user-contributions)
   - [Step 3: Reasoning with SPARQL (Asking an Intelligent Question)](#step-3-reasoning-with-sparql-asking-an-intelligent-question)
4. [How to Run This Demo](#how-to-run-this-demo)
5. [Why This Matters for Flow](#why-this-matters-for-flow)

## Core Concepts

To understand this demo, it's important to grasp a few key ideas from the **Semantic Web** that are foundational to Flow:

- **Decentralized Knowledge**: The vision of a network where any user can contribute their own piece of knowledge from their own device, and have it connect meaningfully with all other knowledge on the network.
- **RDF (Resource Description Framework)**: The basic grammar for stating facts. An RDF statement is a simple three-part sentence called a "triple": a **Subject**, a **Predicate**, and an **Object** (e.g., `(Lagos) (is a) (City)`). This is the fundamental building block of our knowledge graph.
- **Ontology**: A formal "rulebook" or "map legend" for a knowledge domain. It defines the concepts (e.g., `Restaurant`, `Location`) and the rules that govern their relationships. This provides a shared understanding for all participants in the network.
- **OWL (Web Ontology Language)**: The language used to write an ontology. It provides a formal, machine-readable way to express the rules of our domain, enabling a computer to reason about the knowledge without ambiguity.

**The Connection:** The Flow network uses **RDF** to state facts, and an **Ontology** (written in **OWL**) to give those facts shared meaning. This allows the system to not just store data, but to _understand_ it.

## The Proof of Concept: Lagos Food Advisor

### The Scenario

Imagine a decentralized network where different Nigerians share their local food knowledge:

- **Tunde** knows a great, affordable Buka on the Mainland.
- **Amaka** knows a pricey, high-end restaurant in VI.
- **Bayo** knows a mid-range spot on the Island that is great for his vegetarian friend.

Individually, these are isolated facts. Our POC aims to answer a question that no single user could answer alone: **"Find me a restaurant on the Island that is Vegetarian-Friendly but is NOT Pricey."**

A simple keyword search would fail here. Our system will use reasoning to find the correct answer.

### The Technology Stack

- **Language**: Python 3
- **Library**: `rdflib` (a powerful Python library for working with RDF)
- **Data Format**: Turtle (`.ttl`), a clean and readable syntax for RDF.
- **Query Language**: SPARQL (the standard query language for RDF graphs).

## How it Works

The system is composed of three key files:

### Step 1: The Ontology (The Shared Rulebook)

The `ontology.ttl` file defines the core concepts and rules of our food domain. It's the shared understanding that allows knowledge from different users to interoperate.

**Key Snippet from `ontology.ttl`:**

```turtle
# Define the main concepts (Classes)
:Restaurant         a owl:Class .
:Location           a owl:Class .
:PriceRange         a owl:Class .
:DietarySuitability a owl:Class .

# Define a specific type of location
:Island             a :Location .

# Define a specific price range
:Pricey             a :PriceRange .
```

### Step 2: Decentralized Knowledge (User Contributions)

The `user_data.ttl` file simulates knowledge being contributed by three different users on the Flow network. Each user adds facts about restaurants they know, conforming to the shared ontology.

**Key Snippet from `user_data.ttl`:**

```turtle
# Bayo shares a spot he knows is good for his vegetarian friend
user3:ZenGarden a :Restaurant ;
    rdfs:label "Zen Garden" ;
    :locatedIn :Island ;
    :hasPriceRange :MidRange ;
    :catersTo :VegetarianFriendly .

# Amaka shares her favorite spot for a nice dinner
user2:TheGrillHouse a :Restaurant ;
    rdfs:label "The Grill House VI" ;
    :locatedIn :Island ;
    :hasPriceRange :Pricey .
```

### Step 3: Reasoning with SPARQL (Asking an Intelligent Question)

The `advisor.py` script loads both the ontology and the user data into a single knowledge graph. It then executes a SPARQL query that contains logical constraints to find the answer to our complex question.

**The SPARQL Query from `advisor.py`:**

````sparql
PREFIX : <http://flow-project.org/lagosfood#>

SELECT ?restaurantName
WHERE {
    # Find restaurants on the Island that cater to vegetarians
    ?restaurant :locatedIn :Island ;
                :catersTo :VegetarianFriendly ;
                rdfs:label ?restaurantName .

    # Also, get their price range node
    ?restaurant :hasPriceRange ?priceNode .

    # The crucial reasoning step: FILTER OUT the pricey ones.
    FILTER(?priceNode != :Pricey)
}
```This query demonstrates reasoning by finding restaurants that match positive criteria (`:locatedIn :Island`, `:catersTo :VegetarianFriendly`) while simultaneously excluding those that match a negative criterion (`:hasPriceRange :Pricey`).

## How to Run This Demo

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>
````

2. **Install the required library:**

   ```bash
   pip install rdflib
   ```

3. **Run the script:**
   ```bash
   python advisor.py
   ```

**Expected Output:**

```
Loading Lagos Food knowledge base...
Graph loaded with 27 statements.

========================================
Query 1: Find all known restaurants on the Island.
========================================
- Zen Garden
- The Grill House VI

========================================
Query 2: Find a restaurant on the Island that is Vegetarian-Friendly AND not Pricey.
========================================
- Zen Garden
```

## Why This Matters for Flow

This simple demo proves several core tenets of the Flow vision:

1.  **Enables High-Value Monetization**: Bayo's small piece of knowledge became the solution to a specific, complex problem. Flow can track this usage and reward the contributor for the value they created.
2.  **Provides the Foundation for AI Agents**: Our Python script is a rudimentary AI agent. It was given a goal and used reasoning to achieve it. This is the blueprint for building complex agents on Flow that can perform tasks and provide services.
3.  **Demonstrates a Robust, Decentralized Model**: The system's intelligence didn't come from a central server. It _emerged_ from combining a shared set of rules (the ontology) with individual pieces of knowledge contributed by a distributed network of users.

This POC shows that Flow is not just another platform for sharing content; it is an engine for generating **collective intelligence**.
