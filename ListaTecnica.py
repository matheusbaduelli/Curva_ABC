import pandas as pd
import os

def lista_tecnica():

    lista_tecnica1 = pd.read_excel('Estrutura_Produtos_30_06_2025.xls')
    lista_tecnica2 = pd.read_excel('Estrutura_Produtos_30_06_20251.xlsx')
    media = pd.read_excel('Média Kanban key.xlsx')


    lista_concatenada = pd.concat([lista_tecnica1, lista_tecnica2], ignore_index=True)

    lista1 = {
        "Produto":lista_concatenada["Código do Produto"],
        "DescricaoProduto":lista_concatenada["Descrição do produto"],
        "GrupoN1":lista_concatenada["Grupo N1"],
        "CodigoN1":lista_concatenada["Código N1"],
        "Qtde":lista_concatenada["Qtde"],
        "DescricaoN1":lista_concatenada["Descrição N1"],

        
    }
    lista2 = {
        "Produto":lista_concatenada["Código do Produto"],
        "DescricaoProduto":lista_concatenada["Descrição do produto"],
        "GrupoN1":lista_concatenada["Grupo N2"],
        "CodigoN1":lista_concatenada["Código N2"],
        "Qtde":lista_concatenada["Qtde.1"],
        "DescricaoN1":lista_concatenada["Descrição N2"],

        
    }

    lista3 = {
        "Produto":lista_concatenada["Código do Produto"],
        "DescricaoProduto":lista_concatenada["Descrição do produto"],
        "GrupoN1":lista_concatenada["Grupo N3"],
        "CodigoN1":lista_concatenada["Código N3"],
        "Qtde":lista_concatenada["Qtde.2"],
        "DescricaoN1":lista_concatenada["Descrição N3"],

        
    }
    lista4 = {
        "Produto":lista_concatenada["Código do Produto"],
        "DescricaoProduto":lista_concatenada["Descrição do produto"],
        "GrupoN1":lista_concatenada["Grupo N4"],
        "CodigoN1":lista_concatenada["Código N4"],
        "Qtde":lista_concatenada["Qtde.3"],
        "DescricaoN1":lista_concatenada["Descrição N4"],

        
    }


    df1 = pd.DataFrame(lista1)
    df2 = pd.DataFrame(lista2)
    df3 = pd.DataFrame(lista3)
    df4 = pd.DataFrame(lista4)
    list_tecnica_final = pd.concat([df1, df2, df3, df4])

    list_tecnica_final["cod_concat"] = (
    list_tecnica_final["GrupoN1"].apply(lambda x: str(int(x)) if pd.notna(x) else "") +
    list_tecnica_final["CodigoN1"].apply(lambda x: str(int(x)) if pd.notna(x) else "")
    )

    list_tecnica_final = list_tecnica_final[list_tecnica_final["CodigoN1"].notna()]
    list_tecnica_final = list_tecnica_final.drop_duplicates(subset=["Produto","GrupoN1","CodigoN1"])
    list_tecnica_final = list_tecnica_final[["Produto","DescricaoProduto","GrupoN1","cod_concat","CodigoN1","Qtde","DescricaoN1"]]
    


    media = pd.DataFrame(media)
    list_tecnica_final = pd.merge(list_tecnica_final, media, how='left', left_on='Produto', right_on='Codigo')

    list_tecnica_final = pd.DataFrame(list_tecnica_final)

    prioridade = {"A": 0, "B": 1, "c": 2}

    prioridade = pd.DataFrame(prioridade.items(), columns=['Curva', 'Prioridade'])


    list_tecnica_final = pd.merge(list_tecnica_final,prioridade, left_on='Curva', right_on='Curva', how='left')

    list_tecnica_final = list_tecnica_final.sort_values(by="Prioridade")

    list_tecnica_final = list_tecnica_final[list_tecnica_final["GrupoN1"] == 75]

    list_tecnica_final = list_tecnica_final.drop_duplicates(subset=["CodigoN1"], keep='first')

    list_tecnica_final = list_tecnica_final[["cod_concat","DescricaoN1","Curva"]]

    return list_tecnica_final.to_excel("Curva_componentes.xlsx", index=False)
if __name__ == "__main__":
    lista_tecnica()