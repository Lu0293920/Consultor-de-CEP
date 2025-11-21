import requests
import time

# Solicita o CEP
cep_input = input('Informe o CEP: ')

# MELHORIA 1: Limpeza do input
cep = cep_input.replace("-", "").replace(".", "").strip()

if len(cep) != 8:
    print('O CEP é inválido. Certifique-se de digitar 8 números.')
else:
    try:
        start = time.time()
        r = requests.get(f'https://viacep.com.br/ws/{cep}/json/')
        end = time.time()

        # Verifica se a requisição HTTP deu certo (código 200)
        r.raise_for_status() 
        
        dados = r.json()

        
        if "erro" in dados:
            print(f"\n❌ O CEP {cep} não foi encontrado.")
        
        else:
        
            resultado = f"""
    ✅ Consulta Realizada com Sucesso:
    ----------------------------------
    CEP: {dados.get("cep")}
    Logradouro: {dados.get('logradouro', 'N/A')}
    Complemento: {dados.get('complemento', 'N/A')}
    Bairro: {dados.get('bairro', 'N/A')}
    Localidade: {dados.get('localidade')}
    UF: {dados.get('uf')}
    DDD: {dados.get('ddd', 'N/A')}
    
    Tempo de execução: {end - start:.4f} segundos
            """
            print(resultado)
            
    except requests.exceptions.ConnectionError:
        print("\n⚠️  Erro: Sem conexão com a internet.")
    except requests.exceptions.Timeout:
        print("\n⚠️  Erro: O servidor demorou muito para responder.")
    except Exception as e:
        print(f"\n⚠️  Ocorreu um erro inesperado: {e}")