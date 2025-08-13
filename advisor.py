import rdflib

# 1. Create a new, empty Graph.
g = rdflib.Graph()

# 2. Load our knowledge files into the Graph.
print("Loading Lagos Food knowledge base...")
g.parse("ontology.ttl", format="turtle")
g.parse("user_data.ttl", format="turtle")
print(f"Graph loaded with {len(g)} statements.")


# --- QUERY 1: A SIMPLE, DIRECT QUESTION ---
print("\n" + "="*40)
print("Query 1: Find all known restaurants on the Island.")
print("="*40)

query1 = """
    PREFIX : <http://flow-project.org/lagosfood#>
    PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

    SELECT ?restaurantName
    WHERE {
        ?restaurant :locatedIn :Island ;
                    rdfs:label ?restaurantName .
    }
"""
results1 = g.query(query1)
for row in results1:
    print(f"- {row.restaurantName}")


# --- QUERY 2: A COMPLEX QUESTION REQUIRING REASONING ---
print("\n" + "="*40)
print("Query 2: Find a restaurant on the Island that is Vegetarian-Friendly AND not Pricey.")
print("="*40)

# This is the corrected query.
query2 = """
    PREFIX : <http://flow-project.org/lagosfood#>
    PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

    SELECT ?restaurantName
    WHERE {
        # Find restaurants on the Island that cater to vegetarians
        ?restaurant :locatedIn :Island ;
                    :catersTo :VegetarianFriendly ;
                    rdfs:label ?restaurantName .

        # Get their price range node
        ?restaurant :hasPriceRange ?priceNode .

        # The crucial reasoning step: Compare the URI of the price node directly.
        FILTER(?priceNode != :Pricey)
    }
"""
results2 = g.query(query2)

# Check if the query returned any results
if len(list(results2)) == 0:
    print("No matching restaurant found for this specific need.")
else:
    # We need to re-run the query as the generator is exhausted
    for row in g.query(query2):
        # Access the variable by its name from the SELECT clause
        print(f"- {row.restaurantName}")