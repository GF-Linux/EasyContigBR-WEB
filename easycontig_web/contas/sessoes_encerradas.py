"""
sessoes_encerradas.py — as sessoes de que a pessoa ja saiu.

    entrar  ---> autenticacao.entrar_na_sessao     sorteia o numero da sessao e o poe no cookie
    /sair   ---> SessoesEncerradas.encerrar(id)    o numero vai para o banco
    pagina  ---> comum.usuario                     numero encerrado, ou cookie sem numero -> ninguem entrou

O numero e de UM login: sair no computador do laboratorio nao derruba a sessao de casa.
"""

from easycontig_web.dados.banco_sqlite import agora




class SessoesEncerradas:

    def __init__(self, banco):

        self.banco = banco


    def encerrar(self, sessao_id):

        #* a linha fica para sempre: sao uns 50 bytes por saida

        with self.banco.transacao() as con:
            con.execute('INSERT OR IGNORE INTO sessoes_encerradas (id, encerrada_em) VALUES (?,?)', (sessao_id, agora()))


    def encerrada(self, sessao_id):

        with self.banco.conectar() as con:
            return con.execute('SELECT 1 FROM sessoes_encerradas WHERE id=?', (sessao_id,)).fetchone() is not None
