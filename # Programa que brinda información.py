# Programa que brinda información usando match-case con textos

print("--- Buscador de Información ---")
print("Puedes buscar sobre: Shakira, Inception, Highlight, Modern Family, Avengers")

# Usamos .lower() para que no importe si escriben en mayúsculas o minúsculas
tema = input("\nIngresa el nombre de un artista, película o serie: ").strip().lower()

match tema:
    case "shakira":
        print("\n--- Información de Shakira ---")
        print("• Ocupación: Cantante y compositora colombiana.")
        print("• Estilo: Pop, rock y ritmos latinos.")
        print("• Origen: Barranquilla, Colombia.")
    
    case "inception":
        print("\n--- Información de Inception ---")
        print("• Director: Christopher Nolan.")
        print("• Año de estreno: 2010.")
        print("• Sinopsis: Un ladrón que roba secretos a través de los sueños.")
    
    case "highlight":
        print("\n--- Información de Highlight ---")
        print("• Ocupación: Grupo surcoreano de K-pop (antes conocido como Beast).")
        print("• Años activo: Desde 2014 siguiendo sus pasos.")
        print("• Canciones famosas: 12:30, Fiction, Beautiful Night.")
    
    case "modern family":
        print("\n--- Información de Modern Family ---")
        print("• Género: Falso documental y comedia de situaciones.")
        print("• Trama: El día a día de tres ramas de la familia Pritchett-Dunphy.")
    
    case "avengers":
        print("\n--- Información de Avengers ---")
        print("• Tipo: Película de superhéroes de Marvel.")
        print("• Trama: Los héroes más poderosos de la Tierra se unen para salvar al mundo.")
    
    case _:
        print("\nLo siento, no tengo información registrada sobre ese tema.")
        print("Por favor, intenta con uno de la lista disponible.")