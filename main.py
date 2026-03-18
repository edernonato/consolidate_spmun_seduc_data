import os
import time
import pandas as pd



start_time = time.perf_counter()
base_de_dados = "dados_seduc_09032026"

list_dre = os.listdir(base_de_dados)


def build_bulk_file(bulk_list):
    file_name = fr"consolidado\alunos.csv"
    os.makedirs("consolidado", exist_ok=True)

    df = pd.DataFrame(bulk_list)
    df.to_csv(file_name, index=False)  # index=False prevents writing the row indices as a column

    print('Successfully created people_pandas.csv using pandas.')

classes_dict = {}
schools_dict = {}
students = []
classes = []
schools = []
for diretorio in list_dre:
    municipios = os.listdir(fr"{base_de_dados}\{diretorio}")
    for municipio in municipios:
        # if municipio.replace("'", "").replace("-", " ") not in municipios_conveniados_matific:
        #     if municipio.replace("'", "").replace("-", " ") not in lista_municipios_cadastrados.keys():
        #         if municipio.replace("'", "").replace("-", " ") not in nao_cadastrados:
        #             nao_cadastrados.append(municipio)

        df_students = pd.read_csv(fr"{base_de_dados}\{diretorio}\{municipio}\Arquivo de Aluno - {municipio}.csv", sep=';')
        df_classes = pd.read_csv(fr"{base_de_dados}\{diretorio}\{municipio}\Arquivo de Turma - {municipio}.csv", sep=';')
        df_schools = pd.read_csv(fr"{base_de_dados}\{diretorio}\{municipio}\Arquivo de Escola - {municipio}.csv", sep=';')

        for row in df_schools.iterrows():
            index = row[0]
            id_externo_diretoria = row[1].iloc[0]
            nome_diretoria = row[1].iloc[1]
            id_externo_escola = row[1].iloc[2]
            nome_escola = row[1].iloc[3]
            schools_dict[id_externo_escola] = {"id_externo_diretoria":id_externo_diretoria, "nome_diretoria": nome_diretoria, "nome_escola": nome_escola}


        for row in df_classes.iterrows():
            index = row[0]
            id_externo_escola = row[1].iloc[0]
            id_externo_turma = row[1].iloc[1]
            nome_turma = row[1].iloc[2]
            serie = row[1].iloc[3]
            classes_dict[id_externo_turma] = {"id_externo_escola": id_externo_escola, "nome_turma": nome_turma, "serie": serie}



        for row in df_students.iterrows():
            index = row[0]
            id_externo_turma = row[1].iloc[0]
            id_externo_aluno = row[1].iloc[1]
            student_username = id_externo_aluno
            nome_aluno = row[1].iloc[2]

            codigo_escola = classes_dict[id_externo_turma]["id_externo_escola"]
            nome_escola = schools_dict[codigo_escola]["nome_escola"]
            nome_turma = classes_dict[id_externo_turma]["nome_turma"]
            codigo_diretoria = schools_dict[codigo_escola]["id_externo_diretoria"]
            nome_diretoria = schools_dict[codigo_escola]["nome_diretoria"]
            serie = classes_dict[id_externo_turma]["serie"]

            student = {
                "id_externo_escola".upper(): codigo_escola,
                "nome_escola".upper(): nome_escola,
                "id_externo_turma".upper(): id_externo_turma,
                "nome_turma".upper(): nome_turma,
                "id_externo_aluno".upper(): id_externo_aluno,
                "nome_aluno".upper(): nome_aluno,
                "nome_cidade".upper(): municipio,
                "id_externo_diretoria".upper(): codigo_diretoria,
                "diretoria".upper(): nome_diretoria,
                "serie".upper(): serie,

            }

            students.append(student)

print(students)


build_bulk_file(students)
