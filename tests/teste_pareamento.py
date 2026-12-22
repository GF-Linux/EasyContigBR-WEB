"""
teste_pareamento.py — quais arquivos viram a mesma amostra, lendo so o NOME. Os nomes aqui sao os dos lotes reais.

    pareamento.agrupar_por_amostra(nomes) ---> chave + sentido de cada nome ---> grupos
    lote.grupos_do_envio(traces)          ---> o mesmo, e DOIS arquivos no envio viram UM grupo

O QUE SE PROTEGE
  1. o que ja pareava continua pareando igual: _F/_R, sentido no meio seguido do primer, 4 primers por amostra, poco.
  2. sentido COLADO ao numero ('Trypanosoma_10F', '12R') pareia — 12 arquivos reais falhavam sozinhos (VPS, 02/11/2026).
  3. o colado NAO engole primer nem corrida: 'Hep1615R' (letras antes) e 'F13383' (F na frente) nao sao sentido.
  4. o 1/2 antes do sentido so e numero de LEITURA se todo 1 for F e todo 2 for R; senao e a amostra 1 e a amostra 2, e nunca viram uma so.
  5. nome do sequenciador ('..._01_C07'): a placa inteira nao e uma amostra. so 01+02, 03+04..., em pocos vizinhos, e o DNA pode desfazer.
  6. dois arquivos enviados juntos sao um par mesmo com nomes que nao se ligam ('A11_F' + 'B11_R'); tres ou mais, nao.
"""

from pathlib import Path

import random

import pytest

from amostras_sinteticas import fabricar, reverso_complemento

import lote
import orientacao
import pareamento




def grupos(nomes):

    return {grupo.chave: sorted(caminho.name for caminho in grupo.todas) for grupo in pareamento.agrupar_por_amostra(nomes)}




@pytest.mark.parametrize('nome, chave, sentido', [
    ('amostra12_F_BTF2.ab1', 'amostra12', 'F'),
    ('amostra11_R_Hep1615R.ab1', 'amostra11', 'R'),
    ('CapillariaM10_R.ab1', 'CapillariaM10', 'R'),
    ('101 ST_F.ab1', '101 ST', 'F'),
    ('x_1_F.ab1', 'x', 'F'),
    ('x-rev.ab1', 'x', 'R'),
    ('Sequenciamento_F13501_#75192_28042026_02_D08.ab1', 'Sequenciamento_F13501_#75192_28042026', 'R'),
    ('Trypanosoma_10F.ab1', 'Trypanosoma_10', 'F'),
    ('Trypanosoma_10r.ab1', 'Trypanosoma_10', 'R'),
    ('12R.ab1', '12', 'R'),
    ('HEP1615R.ab1', 'HEP1615R', None),
    ('Sequenciamento_F13383_#71712-24022026_C01.ab1', 'Sequenciamento_F13383_#71712-24022026_C01', None),
    ('hepatozoonx24.ab1', 'hepatozoonx24', None),
])
def teste_chave_e_sentido_pelo_nome(nome, chave, sentido):

    assert (pareamento.chave_da_amostra(nome), pareamento.sentido_pelo_nome(nome)) == (chave, sentido)




def teste_palavra_inteira_vence_o_colado():

    #* 'amostra11_R_Hep1615R': o _R_ decide; o primer no fim nao pode ser lido como "1615 + R"

    assert pareamento.primer_pelo_nome('amostra11_R_Hep1615R.ab1') == 'Hep1615R'

    assert pareamento.chave_da_amostra('amostra11_R_Hep1615R.ab1') == 'amostra11'




def teste_lote_com_sentido_colado_pareia():

    nomes = ['Trypanosoma_10F.ab1', 'Trypanosoma_10R.ab1', 'Trypanosoma_11F.ab1', 'Trypanosoma_11R.ab1']

    assert grupos(nomes) == {'Trypanosoma_10': ['Trypanosoma_10F.ab1', 'Trypanosoma_10R.ab1'],
                             'Trypanosoma_11': ['Trypanosoma_11F.ab1', 'Trypanosoma_11R.ab1']}




@pytest.mark.parametrize('nomes, esperado', [
    (['x_1_F', 'x_2_R'], {'x': ['x_1_F', 'x_2_R']}),                                                    # numero de leitura: continua um par
    (['cao_12_1_F', 'cao_12_2_R', 'cao_13_1_F', 'cao_13_2_R'], {'cao_12': ['cao_12_1_F', 'cao_12_2_R'], 'cao_13': ['cao_13_1_F', 'cao_13_2_R']}),
    (['Maca_1_F', 'Maca_1_R', 'Maca_2_F', 'Maca_2_R'], {'Maca_1': ['Maca_1_F', 'Maca_1_R'], 'Maca_2': ['Maca_2_F', 'Maca_2_R']}),
    (['am 1-fwd', 'am 1-rev'], {'am 1': ['am 1-fwd', 'am 1-rev']}),
    (['Maca_1_F_BTF2', 'Maca_1_R_BTR2', 'Maca_2_F_BTF2'], {'Maca_1': ['Maca_1_F_BTF2', 'Maca_1_R_BTR2'], 'Maca_2': ['Maca_2_F_BTF2']}),
    (['Maca_1_R', 'Maca_2_F'], {'Maca_1': ['Maca_1_R'], 'Maca_2': ['Maca_2_F']}),                       # os parceiros nao vieram: nao inventa par
    (['Maca_1_F', 'Maca_2_R', 'Maca_3_F', 'Maca_3_R'], {'Maca_1': ['Maca_1_F'], 'Maca_2': ['Maca_2_R'], 'Maca_3': ['Maca_3_F', 'Maca_3_R']}),
    (['1_F', '1_R', '2_F', '2_R'], {'1': ['1_F', '1_R'], '2': ['2_F', '2_R']}),
])
def teste_numero_da_amostra_nao_e_numero_da_leitura(nomes, esperado):

    #! Maca_1 e Maca_2 sao dois individuos: nunca um grupo so

    assert {chave: [Path(nome).stem for nome in arquivos] for chave, arquivos in grupos([f'{nome}.ab1' for nome in nomes]).items()} == esperado




def teste_quatro_primers_por_amostra_continuam_juntos():

    nomes = ['amostra11_F_Hep300.ab1', 'amostra11_F_HepRF_M.ab1', 'amostra11_R_Hep1615R.ab1', 'amostra11_R_Hep900.ab1', 'amostra127_F_Hep300.ab1']

    assert [len(caminhos) for caminhos in grupos(nomes).values()] == [4, 1]




@pytest.mark.parametrize('nomes, chave', [
    (['A11_F.ab1', 'B11_R.ab1'], 'A11 + B11'),
    (['amostra165_F_Hep900.ab1', 'amostra70_R_Hep900.ab1'], 'amostra165 + amostra70'),
    (['Sequenciamento_F13383_#71712-24022026_A01.ab1', 'Sequenciamento_F13383_#71712-24022026_B01.ab1'],
     'Sequenciamento_F13383_#71712-24022026_A01 + Sequenciamento_F13383_#71712-24022026_B01'),
])
def teste_dois_arquivos_no_envio_sao_um_par(nomes, chave):

    (grupo,) = lote.grupos_do_envio([Path(nome) for nome in nomes])

    assert grupo.chave == chave and sorted(caminho.name for caminho in grupo.todas) == sorted(nomes)




def teste_par_que_o_nome_ja_liga_fica_como_esta():

    (grupo,) = lote.grupos_do_envio([Path('amostra12_F_BTF2.ab1'), Path('amostra12_R_BTR2.ab1')])

    assert grupo.chave == 'amostra12' and [caminho.name for caminho in grupo.todas] == ['amostra12_F_BTF2.ab1', 'amostra12_R_BTR2.ab1']




def teste_tres_arquivos_soltos_nao_viram_um_grupo():

    #! a excecao e SO para dois: num lote, arquivo sem par continua sozinho e o relatorio diz por que

    assert len(lote.grupos_do_envio([Path('A01.ab1'), Path('B01.ab1'), Path('C01.ab1')])) == 3




def teste_o_orientacao_le_o_sentido_colado_como_a_mesma_amostra():

    #* o par Trypanosoma_10F/10R saia do montagem.py com "os nomes nao confirmam que sao o mesmo individuo"

    nomes = ['Trypanosoma_10F.ab1', 'Trypanosoma_10R.ab1', 'Trypanosoma_11F.ab1', 'Trypanosoma_11R.ab1', 'Trypanosoma_12F.ab1', 'Trypanosoma_12R.ab1']

    identificadores = orientacao.tokens_identificadores(nomes)

    assert orientacao.afinidade_dos_nomes('Trypanosoma_10F.ab1', 'Trypanosoma_10R.ab1', identificadores) == 1.0

    assert orientacao.afinidade_dos_nomes('Trypanosoma_10F.ab1', 'Trypanosoma_11R.ab1', identificadores) == 0.0




def placa(numeros, prefixo='Seq_F1_X_17122024', primeiro=16):

    #* nomes do sequenciador: numero da leitura + poco, descendo as colunas da placa

    return [f'{prefixo}-{n:02}_{"ABCDEFGH"[(primeiro + n - 1) % 8]}{(primeiro + n - 1) // 8 + 1:02}.ab1' for n in numeros]




def teste_placa_do_sequenciador_nao_vira_uma_amostra():

    #! o prefixo e igual na placa toda: sem olhar o numero, tudo virava uma amostra so

    nomes = placa(range(1, 37))

    assert [sorted(caminhos) for caminhos in grupos(nomes).values()] == [nomes[i:i + 2] for i in range(0, 36, 2)]




def teste_placa_com_falhas_nao_escorrega():

    #* faltam a 03 e a 08: a 04 e a 07 ficam sozinhas, e a 05 continua com a 06

    nomes = placa([1, 2, 4, 5, 6, 7])

    assert [len(caminhos) for caminhos in grupos(nomes).values()] == [2, 1, 2, 1]




def teste_numeros_seguidos_em_pocos_distantes_nao_pareiam():

    assert len(grupos(['x_01_A01.ab1', 'x_02_G09.ab1', 'x_03_B01.ab1', 'x_04_C01.ab1'])) == 3




def teste_um_par_so_do_sequenciador_guarda_a_chave_de_sempre():

    nomes = ['Corrida_F1_#1_01012026_01_C08.ab1', 'Corrida_F1_#1_01012026_02_D08.ab1']

    assert grupos(nomes) == {'Corrida_F1_#1_01012026': nomes}




def fabrica_placa(pasta, lados):

    #* uma leitura por letra de `lados`; F e R saem do mesmo gene

    acaso = random.Random(7)

    gene = ''.join(acaso.choice('ACGT') for _ in range(500))

    traces = [pasta / nome for nome in placa(range(1, len(lados) + 1))]

    for i, (trace, lado) in enumerate(zip(traces, lados)):
        fabricar(trace, gene if lado == 'F' else reverso_complemento(gene), i)

    return traces




@pytest.mark.parametrize('lados, tamanhos', [
    ('FRRFFR', [2, 2, 2]),                #* alternada; o R pode vir antes do F
    ('FRFRFF', [1, 1, 1, 1, 1, 1]),       #! um par no mesmo sentido desfaz a placa toda: se ela nao e alternada, os outros sao sorte
    ('FFFRRR', [1, 1, 1, 1, 1, 1]),       #* em blocos: 01 e 02 sao DUAS amostras. nao da para saber quem e de quem: ninguem e juntado
])
def teste_o_dna_desfaz_a_placa_em_blocos(tmp_path, lados, tamanhos):

    assert [len(grupo.todas) for grupo in lote.grupos_do_envio(fabrica_placa(tmp_path, lados))] == tamanhos
