import json 
import csv

class Dados:
    def __init__(self, path, tipo_dados):
        self.path = path
        self.tipo_dados = tipo_dados
        self.dados = self.leitura_dados()
        self.nome_colunas = self.get_columns() 
        self.qtd_linhas = self.size_data()

    def leitura_json(self):
        with open(self.path, 'r') as file:
            return json.load(file)

    def leitura_csv(self):
        dados_csv = []
        with open(self.path, 'r') as file:
            spamreader = csv.DictReader(file, delimiter=',')
            for row in spamreader:
                dados_csv.append(row)
        return dados_csv

    def leitura_dados(self):
        if self.tipo_dados == 'csv':
            return self.leitura_csv()
        elif self.tipo_dados == 'json':
            return self.leitura_json()
        elif self.tipo_dados == 'list':
            dados = self.path
            self.path = 'lista em memoria'
        return []

    def get_columns(self):
        if len(self.dados) == 0:
            return []
        return list(self.dados[0].keys())
    
    def rename_columns(self, key_mapping):
        new_dados = []
    
        for old_dict in self.dados:
            dict_temp = {}
            for old_key, value in old_dict.items():
                dict_temp[key_mapping[old_key]] = value 
            new_dados.append(dict_temp)

        self.dados = new_dados
        self.nome_colunas = self.get_columns()

    
    def size_data(self):
        return len(self.dados)


    @staticmethod
    def join(dadosA, dadosB):
        combined = dadosA.dados + dadosB.dados

        # cria objeto sem chamar __init__
        novo = Dados.__new__(Dados)
        novo.path = None
        novo.tipo_dados = 'list'
        novo.dados = combined

        # pega TODAS as colunas existentes nos dois arquivos
        all_columns = set()
        for item in combined:
            all_columns.update(item.keys())

        novo.nome_colunas = list(all_columns)
        novo.qtd_linhas = len(combined)

        return novo

    

    
    def transformando_dados_tabela(self):
        dados_combinados_tabela = [self.nome_colunas]

        for row in self.dados:
            linha = []
            for coluna in self.nome_colunas:
                linha.append(row.get(coluna, 'Indisponível'))
            dados_combinados_tabela.append(linha)

        return dados_combinados_tabela
    
    def salvando_dados(self, path):
        dados_combinados_tabela = self.transformando_dados_tabela()
        with open (path, 'w') as file:
            writer = csv.writer(file)
            writer.writerows(dados_combinados_tabela)


