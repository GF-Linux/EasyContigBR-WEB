"""
teste_backup.py — tools/backup.sh de ponta a ponta, sobre uma pasta de dados de mentira.

    dados/ (fila.sqlite3 + lotes/) --backup.sh--> destino/<carimbo>/ (fila.sqlite3 + lotes/)

Como root o script abre o banco com o usuario dono dos dados; isso so se ve rodando como root, e nao e conferido aqui.
"""

import os
import shutil
import sqlite3
import subprocess
import time

import pytest

from conftest import RAIZ
from easycontig_web.dados.banco_sqlite import BancoSqlite
from easycontig_web.processamento.fila_de_lotes import FilaDeLotes


pytestmark = pytest.mark.skipif(not (shutil.which('sqlite3') and shutil.which('rsync')), reason='o backup.sh usa o sqlite3 e o rsync da maquina')




@pytest.fixture
def dados(tmp_path):

    pasta = tmp_path / 'dados'

    banco = BancoSqlite(pasta / 'fila.sqlite3')

    banco.preparar()

    lote_id = FilaDeLotes(banco).novo_lote('a@ufrrj.br', 'corrida', 1)

    (pasta / 'lotes' / lote_id).mkdir(parents=True)

    (pasta / 'lotes' / lote_id / 'a.ab1').write_bytes(b'x')

    return pasta




def fazer_backup(dados, **ambiente):

    destino = dados.parent / 'destino'

    saida = subprocess.run(['bash', str(RAIZ / 'tools' / 'backup.sh'), str(dados), str(destino)], capture_output=True, text=True, env={**os.environ, **ambiente})

    return saida, sorted(destino.iterdir())




def teste_o_backup_copia_o_banco_e_os_arquivos(dados):

    saida, copias = fazer_backup(dados)

    assert saida.returncode == 0, saida.stderr

    con = sqlite3.connect(copias[0] / 'fila.sqlite3')

    assert con.execute('SELECT COUNT(*) FROM lotes').fetchone()[0] == 1 and len(list(copias[0].glob('lotes/*/a.ab1'))) == 1

    con.close()

    assert (copias[0] / 'fila.sqlite3').stat().st_mode & 0o777 == 0o600




def teste_link_no_lugar_da_pasta_e_recusado(dados, tmp_path):

    shutil.rmtree(dados / 'lotes')

    (tmp_path / 'outra').mkdir()

    (dados / 'lotes').symlink_to(tmp_path / 'outra')

    saida, copias = fazer_backup(dados)

    assert saida.returncode == 1 and 'é um link' in saida.stderr and copias == []




def teste_falha_no_meio_nao_deixa_pasta_com_cara_de_backup(dados, tmp_path):

    (tmp_path / 'bin').mkdir()

    falso = tmp_path / 'bin' / 'rsync'

    falso.write_text('#!/bin/sh\nexit 24\n')

    falso.chmod(0o755)

    saida, copias = fazer_backup(dados, PATH=f'{falso.parent}:{os.environ["PATH"]}')

    assert saida.returncode == 24 and copias == []




def teste_o_segundo_backup_aproveita_os_arquivos_do_primeiro(dados):

    fazer_backup(dados)

    time.sleep(1.1)  #* o nome da pasta tem resolucao de segundo

    saida, copias = fazer_backup(dados)

    assert len(copias) == 2 and 'does not exist' not in saida.stderr

    assert next(copias[1].glob('lotes/*/a.ab1')).stat().st_nlink == 2
