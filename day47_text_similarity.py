import requests
import math
API_URL="http://localhost:11434/api/embed"
MODEL_NAME="all-minilm"
print("python text similarity checker")
print(20*"-")
qury=input("enter the question:").strip()
document=[
    "python is a programming language used to build software.",
    "Agentic ai system use tools and make desicions to complete task.",
    "SQLite is database used to store information to tables"
]
if not qury:
    print("Error:plase enter the question")
else:
    text=[qury]+document
    payload={
        "model":MODEL_NAME,
        "input":text
    }
    try:
        print("\ngenerating embedding...")
        response=requests.post(
            API_URL,
            json=payload,
            timeout=120
        )
        response.raise_for_status()
        data=response.json()
        vectors=data["embeddings"]
        if len(vectors)!=len(text):
            raise valueError("unexpecter numberr of vectors")
        if not vectors or any(len(vector)!=len(vectors[0])for vector in vectors):
            raise valueError("vector demetion not match")
        def cosine_similarity(vector_a,vector_b):
            dot_product=sum(a*b for a,b in zip (vector_a,vector_b))
            magitude_a=math.sqrt(sum(a*a for a in vector_a))
            magitude_b=math.sqrt(sum(b*b for b in vector_b))
            if magitude_a==0 or magitude_b==0:
                return 0.0
            return dot_product/(magitude_a*magitude_b)
        query_vector=vectors[0]
        results=[]
        for index,document in enumerate(document):
            document_vector=vectors[index+1]
            score=cosine_similarity(query_vector,document_vector)
            results.append((document,score))
        results.sort(key=lambda item:item[1],reverse=True)
        print("\nseaching the result..")
        print(20*"-")
        print("vector demensions:",len(query_vector))
        for rank,(document,score) in enumerate(results,start=1):
            print(f"Rank:{rank}")
            print("sentance:",document)
            print("similarity:",round(score,4))
        print("\nsimilarity compare complated")
    except requests.exceptions.ConnectionError:
        print("\nconnection error")
        print("plase start ollama")
    except requests.exceptions.Timeout:
        print("\nrequsts timeout")
    except requests.exceptions.HTTPError:
        print("\napi error")
        print(response.text)
    except (KeyError,ValueError,TypeError)as Error:
        print("\ndata procession error:",Error)
    except requests.exceptions.RequestException as error:
        print("\nrequests failed:",error)





        
        
        


