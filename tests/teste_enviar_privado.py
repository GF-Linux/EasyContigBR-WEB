"""
teste_enviar_privado.py — tools/enviar_privado.sh nao escolhe destino sozinho.

    sem destino --> sai com erro e o uso, sem chamar ssh nem rsync

O envio de verdade pede o nucleo e o front, que ficam fora do git; aqui so a recusa.
"""

import os
import subprocess

from conftest import RAIZ




def teste_sem_destino_recusa_antes_de_chamar_a_rede(tmp_path):

    chamadas = tmp_path / 'chamadas'

    for programa in ('ssh', 'rsync'):  #* na frente dos verdadeiros no PATH: um script que voltasse a ter destino padrao cairia aqui, e nao na VPS

        falso = tmp_path / programa

        falso.write_text(f'#!/bin/sh\necho {programa} >> "{chamadas}"\nexit 1\n')

        falso.chmod(0o755)

    saida = subprocess.run(['bash', str(RAIZ / 'tools' / 'enviar_privado.sh')], capture_output=True, text=True, env={**os.environ, 'PATH': f'{tmp_path}:{os.environ["PATH"]}'})

    assert saida.returncode != 0 and 'uso: enviar_privado.sh <destino>' in saida.stderr

    assert not chamadas.exists()
