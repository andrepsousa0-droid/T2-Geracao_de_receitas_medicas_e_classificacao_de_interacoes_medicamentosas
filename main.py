from typing import Dict, Any, List, Tuple
from logic import read_csv_matrix, generate_synthetic_prescriptions, export_to_json

def main() -> None:
    """
    Orquestra o sistema de geração sintética de receitas médicas.

    Esta função centraliza o fluxo de execução, coordenando a leitura da
    matriz de interações, a geração de registos de utentes e a respetiva
    exportação para o formato JSON.

    Raises
    ------
    FileNotFoundError
        Disparado caso o ficheiro CSV de entrada não seja encontrado.
    ValueError
        Disparado quando os dados falham a validação estrutural ou lógica.
    TypeError
        Disparado em caso de passagem de tipos de dados incorretos.
    IOError
        Disparado perante falhas na escrita do ficheiro de destino.
    Exception
        Captura qualquer falha genérica não prevista no fluxo principal.
    """
    print("A iniciar o sistema de orquestração do Maquinista...")
    print("A definir parâmetros de configuração e caminhos de ficheiros...")
    
    csv_input_path: str = "Interacoes_medicamentosas.csv"
    json_output_path: str = "receitas_medicas.json"
    num_patients: int = 100
    
    try:
        print("A iniciar a leitura da matriz de interações a partir do ficheiro CSV...")
        
        extracted_tuple: Tuple[List[str], Dict[Tuple[str, str], int]] = read_csv_matrix(
            file_path=csv_input_path
        )
        
        medications_list: List[str] = extracted_tuple[0]
        interaction_matrix: Dict[Tuple[str, str], int] = extracted_tuple[1]
        
        print("Matriz de interações extraída com sucesso.")
        print("A iniciar a geração das receitas médicas sintéticas...")
        
        synthetic_prescriptions: List[Dict[str, Any]] = generate_synthetic_prescriptions(
            num_records=num_patients,
            meds_list=medications_list,
            interaction_matrix=interaction_matrix
        )
        
        print("Receitas médicas geradas com sucesso. A preparar a exportação...")
        
        export_to_json(
            data=synthetic_prescriptions,
            file_path=json_output_path
        )
            
        print("Processo de integração terminado com sucesso. Os resultados encontram-se exportados no ficheiro JSON.")
        
    except FileNotFoundError as file_error:
        print("Erro de Leitura de Ficheiro: Não foi possível localizar o ficheiro CSV base na diretoria.")
        print(file_error)
    except ValueError as validation_error:
        print("Erro de Validação Lógica: Ocorreu uma anomalia nos valores processados.")
        print(validation_error)
    except TypeError as type_error:
        print("Erro de Tipagem: Inconsistência nos tipos de dados injetados nas funções.")
        print(type_error)
    except IOError as io_error:
        print("Erro de Escrita: Falha ao tentar gravar o ficheiro JSON de destino.")
        print(io_error)
    except Exception as general_error:
        print("Erro Crítico de Integração: Ocorreu uma falha inesperada no sistema central.")
        print(general_error)

if __name__ == "__main__":
    main()

