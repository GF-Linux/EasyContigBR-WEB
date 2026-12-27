"""
teste_enviar_privado.py — tools/enviar_privado.sh nao escolhe destino sozinho.

    sem destino ----------------------> sai com erro e o uso, sem chamar ssh nem rsync
    oficina.js com comentario no topo -> chega sem ele; o daqui nao muda
    comentario que nao fecha ----------> FALHOU antes de mandar qualquer arquivo

O envio de verdade pede o nucleo e o front, que ficam fora do git; aqui a origem e o destino sao pastas de mentira.
"""

import os
import shutil
import subprocess

import pytest

from conftest import RAIZ

CODIGO = "(function () {\n  /* fica */\n  'use strict';\n})();\n"

PLANTA = '/*\noficina.js — planta\n    /api/lotes/{id}\n*/\n\n'




def teste_sem_destino_recusa_antes_de_chamar_a_rede(tmp_path):

    chamadas = tmp_path / 'chamadas'

    for programa in ('ssh', 'rsync'):  #* na frente dos verdadeiros no PATH: um script que voltasse a ter destino padrao cairia aqui, e nao na VPS

        falso = tmp_path / programa

        falso.write_text(f'#!/bin/sh\necho {programa} >> "{chamadas}"\nexit 1\n')

        falso.chmod(0o755)

    saida = subprocess.run(['bash', str(RAIZ / 'tools' / 'enviar_privado.sh')], capture_output=True, text=True, env={**os.environ, 'PATH': f'{tmp_path}:{os.environ["PATH"]}'})

    assert saida.returncode != 0 and 'uso: enviar_privado.sh <destino>' in saida.stderr

    assert not chamadas.exists()




def _enviar(tmp_path, oficina, por_link=False):

    #* uma origem de mentira com o script de verdade: um modulo, um template e o estatico

    origem, destino = tmp_path / 'origem', tmp_path / 'destino'

    for pasta in (origem / 'tools', origem / 'easycontig_web' / 'templates', origem / 'easycontig_web' / 'estatico', destino / 'easycontig_web'):
        pasta.mkdir(parents=True)

    shutil.copy(RAIZ / 'tools' / 'enviar_privado.sh', origem / 'tools')

    for raiz in (origem, destino):
        (raiz / 'pyproject.toml').write_text('py-modules = [\n  "montagem",\n]\n')

    (origem / 'montagem.py').write_text('')

    (origem / 'easycontig_web' / 'templates' / 'base.html').write_text('')

    (origem / 'easycontig_web' / 'estatico' / 'favicon.svg').write_text('<svg/>')

    (origem / 'easycontig_web' / 'estatico' / 'oficina.js').write_text(oficina, encoding='utf-8')

    if por_link:

        verdadeira = (origem / 'easycontig_web' / 'estatico').rename(tmp_path / 'estatico-de-verdade')

        (origem / 'easycontig_web' / 'estatico').symlink_to(verdadeira)

    saida = subprocess.run(['bash', str(origem / 'tools' / 'enviar_privado.sh'), str(destino)], capture_output=True, text=True, env={**os.environ, 'TMPDIR': str(tmp_path)})

    assert (origem / 'easycontig_web' / 'estatico' / 'oficina.js').read_text(encoding='utf-8') == oficina, 'o original e a unica copia da documentacao'

    assert not list(tmp_path.glob('tmp.*')), 'a pasta temporaria ficou para tras'

    return saida, destino




@pytest.mark.skipif(not shutil.which('rsync'), reason='rsync não instalado')
@pytest.mark.parametrize('topo', [PLANTA, '/* uma linha */\n', ''])
def teste_o_oficina_chega_sem_o_comentario_do_topo(tmp_path, topo):

    saida, destino = _enviar(tmp_path, topo + CODIGO)

    assert saida.returncode == 0, saida.stderr

    assert (destino / 'easycontig_web' / 'estatico' / 'oficina.js').read_text(encoding='utf-8') == CODIGO

    assert (destino / 'easycontig_web' / 'estatico' / 'favicon.svg').read_text() == '<svg/>'




@pytest.mark.skipif(not shutil.which('rsync'), reason='rsync não instalado')
def teste_pasta_que_e_link_nao_zera_o_original(tmp_path):

    saida, destino = _enviar(tmp_path, PLANTA + CODIGO, por_link=True)

    assert saida.returncode == 0, saida.stderr

    assert (destino / 'easycontig_web' / 'estatico' / 'oficina.js').read_text(encoding='utf-8') == CODIGO




def teste_comentario_que_nao_fecha_nao_manda_nada(tmp_path):

    saida, destino = _enviar(tmp_path, '/* aberto\n(function () {})();\n')

    assert saida.returncode != 0 and 'FALHOU' in saida.stderr

    assert not (destino / 'montagem.py').exists() and not (destino / 'easycontig_web' / 'estatico').exists()
