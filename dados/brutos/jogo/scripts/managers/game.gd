extends Node
## Autoload "Game": lista de fases, progresso salvo (estrelas e recordes) e troca de telas.

const MENU := "res://scenes/ui/main_menu.tscn"
const LEVELS := [
	{"scene": "res://scenes/levels/level_01.tscn", "area": "Bosque dos Caminhos Perdidos", "name": "O Primeiro Traço", "topic": "vetor deslocamento"},
	{"scene": "res://scenes/levels/level_02.tscn", "area": "Bosque do Anel Partido", "name": "Direções Perdidas", "topic": "componentes x e y"},
	{"scene": "res://scenes/levels/level_03.tscn", "area": "Cavernas da Resultante", "name": "O Salto do Fluxo", "topic": "dash: vetores unitários"},
	{"scene": "res://scenes/levels/level_04.tscn", "area": "Galerias Enevoadas", "name": "A Ponte Partida", "topic": "componentes negativas"},
	{"scene": "res://scenes/levels/level_05.tscn", "area": "Cidadela Suspensa", "name": "Dois Caminhos", "topic": "subtração sob pressão"},
	{"scene": "res://scenes/levels/level_06.tscn", "area": "Catedral do Nulo", "name": "Guardião Nulo", "topic": "chefe: vetores de ataque"},
	{"scene": "res://scenes/levels/level_07.tscn", "area": "Picos de Gelo Eterno", "name": "Soma de Caminhos", "topic": "soma de vetores"},
	{"scene": "res://scenes/levels/level_08.tscn", "area": "Cascatas Congeladas", "name": "Escala do Vento", "topic": "multiplicação por escalar"},
	{"scene": "res://scenes/levels/level_09.tscn", "area": "Dunas de Vetrium", "name": "Combinações", "topic": "combinação linear"},
	{"scene": "res://scenes/levels/level_10.tscn", "area": "Ruínas do Sol Partido", "name": "Norma do Abismo", "topic": "norma |v|"},
	{"scene": "res://scenes/levels/level_11.tscn", "area": "Pântano das Luzes", "name": "Produto Escalar", "topic": "produto escalar"},
	{"scene": "res://scenes/levels/level_12.tscn", "area": "Templo Submerso", "name": "Projeções", "topic": "projeção"},
	{"scene": "res://scenes/levels/level_13.tscn", "area": "Forja Vulcânica", "name": "Base e Coordenadas", "topic": "base e coordenadas"},
	{"scene": "res://scenes/levels/level_14.tscn", "area": "Rios de Magma", "name": "Rotação", "topic": "matriz de rotação"},
	{"scene": "res://scenes/levels/level_15.tscn", "area": "Vazio Estelar", "name": "Transformações", "topic": "transformação linear"},
	{"scene": "res://scenes/levels/level_16.tscn", "area": "Coração da Ruptura", "name": "Determinante", "topic": "determinante"},
	{"scene": "res://scenes/levels/level_17.tscn", "area": "Limiar Estilhaçado", "name": "Reflexos Partidos", "topic": "reflexão"},
	{"scene": "res://scenes/levels/level_18.tscn", "area": "Mar de Fragmentos", "name": "Eixos Perdidos", "topic": "base e coordenadas"},
	{"scene": "res://scenes/levels/level_19.tscn", "area": "Ilhas da Espiral", "name": "Órbita Desfeita", "topic": "matriz de rotação"},
	{"scene": "res://scenes/levels/level_20.tscn", "area": "Vórtice do Absoluto", "name": "O Absoluto Vetorial", "topic": "determinante e transformações"},
]

## Habilidades: compradas com pontos no Sábio Viajante.
const SKILLS := [
	{"id": "tracador_2", "name": "Traçador Nível II", "desc": "alcance 26 tiles, +3 s de energia.", "cost": 1},
	{"id": "tracador_3", "name": "Traçador Nível III", "desc": "32 tiles, +1 carga por área e os 3 modos vetoriais.", "cost": 2, "requires": "tracador_2"},
	{"id": "tracador_4", "name": "Visão do Fluxo", "desc": "alcance 44 tiles: trace de muito longe.", "cost": 3, "requires": "tracador_3"},
	{"id": "folego", "name": "Pulo Duplo", "desc": "permite pular uma vez no ar. Pisar no chão recarrega.", "cost": 1},
	{"id": "impulso_duplo", "name": "Impulso Duplo", "desc": "2 dashes por voo.", "cost": 2},
	{"id": "amplificacao", "name": "Amplificação k·v", "desc": "golpe k = 1,5: maior, +1 dano.", "cost": 2},
	{"id": "folego_2", "name": "Pulo Duplo II", "desc": "o segundo pulo ganha mais altura.", "cost": 2, "requires": "folego"},
	{"id": "parry_largo", "name": "Escudo Refletor", "desc": "janela do parry 0,3 s (era 0,2 s).", "cost": 2},
	{"id": "energia", "name": "Bateria Vetorial", "desc": "+2 de energia de tiro, recarga 50% mais rápida.", "cost": 2},
	{"id": "golpe_longo", "name": "Golpe Longo", "desc": "golpe vetorial 20% maior.", "cost": 1},
	{"id": "dash_longo", "name": "Impulso Longo", "desc": "dash dura 30% mais (vai mais longe).", "cost": 2, "requires": "impulso_duplo"},
	{"id": "carga_inicial", "name": "Carga Inicial", "desc": "+1 carga do Fluxo ao começar cada fase.", "cost": 2},
	{"id": "vida_extra", "name": "Coração Extra", "desc": "começa cada fase com 4 vidas.", "cost": 3},
	{"id": "lanca_absoluta", "name": "Lança do Fluxo", "desc": "aparece quando o núcleo do Absoluto abrir (fase 20). Acerte para tirar 10 de vida.", "cost": 15},
]
## Emblemas (como brasões): escolha UM por vez; ele muda o GOLPE VETORIAL do Kael.
## Liberados ao vencer a área indicada (0 = desde o começo).
const EMBLEMS := [
	{"id": "versor", "name": "Emblema do Versor", "desc": "golpe padrão: combo de 3; o 3º golpe é maior e tira 2.", "unlock": 0},
	{"id": "ceifador", "name": "Emblema do Ceifador k·v", "desc": "arco enorme (área ×1,7) e +1 de dano, porém mais lento; combo de 2.", "unlock": 6},
	{"id": "andarilho", "name": "Emblema do Andarilho", "desc": "golpes quase 2× mais rápidos e um pouco menores; combo de 5.", "unlock": 8},
	{"id": "ortogonal", "name": "Emblema Ortogonal", "desc": "golpe em cruz: acerta na direção v e na perpendicular v⊥ (v·v⊥ = 0).", "unlock": 11},
	{"id": "resultante", "name": "Emblema da Resultante", "desc": "cada golpe solta uma onda vetorial curta, sem gastar energia.", "unlock": 13},
]
## Amuletos: liberados ao vencer a área indicada. Cada um custa "notch" ENGASTES do Fluxo;
## dá para equipar vários ao mesmo tempo, desde que a soma caiba nos engastes que o Kael tem.
const AMULETS := [
	{"id": "versor", "name": "Amuleto do Versor", "desc": "dash 25% mais rápido.", "unlock": 1, "notch": 1},
	{"id": "escalar", "name": "Amuleto Escalar", "desc": "área do golpe x1,4.", "unlock": 2, "notch": 2},
	{"id": "fluxo", "name": "Amuleto do Fluxo", "desc": "+50% energia do Traçador.", "unlock": 3, "notch": 2},
	{"id": "nulo", "name": "Amuleto Nulo", "desc": "anula o 1º dano da área.", "unlock": 4, "notch": 3},
	{"id": "gravitacional", "name": "Amuleto Gravitacional", "desc": "queda 25% mais lenta (g menor ao cair).", "unlock": 7, "notch": 1},
	{"id": "areia", "name": "Amuleto da Areia", "desc": "imune a vento (o do deserto e o do Colosso).", "unlock": 9, "notch": 1},
	{"id": "fortuna", "name": "Amuleto da Fortuna", "desc": "encaixes exatos valem +50% VetorCoins.", "unlock": 10, "notch": 2},
	{"id": "espelho", "name": "Amuleto do Espelho", "desc": "parry devolve tiros com 3 de dano.", "unlock": 12, "notch": 2},
	{"id": "orbita", "name": "Amuleto da Órbita", "desc": "+1 dash no ar.", "unlock": 14, "notch": 2},
	{"id": "determinante", "name": "Amuleto do Determinante", "desc": "+1 vida e +1 carga ao começar a fase.", "unlock": 16, "notch": 3},
]
const IRIS_SHADER := preload("res://assets/shaders/portal_iris.gdshader")

var save_path: String = "user://progresso.cfg"
## true enquanto Kael atravessa um portal (a próxima fase faz a animação de chegada).
var arriving: bool = false
var _iris: ColorRect
var _summary: VBoxContainer
var _summary_stars: StarRow
var _summary_time: Label
var _summary_coins: Label
var _busy: bool = false
var best_time: Dictionary = {}
var best_stars: Dictionary = {}
var skills: Dictionary = {}
## Amuletos equipados (vários, somando no máximo `notches` engastes).
var equipped: Array[String] = []
## Emblema escolhido (muda o golpe).
var emblem: String = "versor"
## Engastes do Fluxo: espaços para amuletos. Começa com 3; o Sábio Viajante vende mais (até 8).
var notches: int = 3
const MAX_NOTCHES := 8
## Relíquias Vetoriais achadas nos baús secretos (moeda para o Sábio de Vetrúnia, mais adiante).
var relics: int = 0
## Baús já abertos ("fase:x:y"), para não pegar a mesma relíquia duas vezes.
var opened_chests: Dictionary = {}
## A introdução da primeira fase já foi vista?
var intro_seen: bool = false
## Dicas liberadas por fragmento ("fase:Fragmento" -> degrau 1..3), só durante a sessão.
var hints: Dictionary = {}
var hints_used: int = 0
## Fases que já tiveram a revisão relâmpago nesta sessão.
var reviews_done: Dictionary = {}
## Tipos de inimigo que a NOVA já apresentou (salvo): cada um é explicado uma vez só no jogo.
var introduced: Dictionary = {}
## Economia: acertar o encaixe EXATO de um fragmento vale VetorCoins (pagas no fim da fase).
## O Sábio Viajante (aparece ao acaso depois da fase 6) troca VetorCoins por pontos de habilidade,
## e as habilidades são compradas com pontos. Estrelas viraram só pontuação.
const COINS_PER_POINT := 20
const SHOP_UNLOCK_LEVEL := 6
var vetorcoins: int = 0
var skill_points: int = 0
## Mural de Missões (como os quadros de pedidos do Silksong): contam sozinhas e pagam VetorCoins.
## kind = evento que conta; detail = filtro opcional (ex.: nome do inimigo).
const QUESTS := [
	{"id": "caca_10", "text": "Derrote 10 inimigos", "kind": "kill", "goal": 10, "reward": 15},
	{"id": "ortogonais", "text": "Derrote 5 Ortogonais", "kind": "kill", "detail": "Ortogonal", "goal": 5, "reward": 15},
	{"id": "colineares", "text": "Derrote 5 Colineares", "kind": "kill", "detail": "Colinear", "goal": 5, "reward": 15},
	{"id": "exatos", "text": "Faça 3 encaixes exatos de primeira", "kind": "exact_first", "goal": 3, "reward": 20},
	{"id": "parries", "text": "Acerte 5 parries", "kind": "parry", "goal": 5, "reward": 15},
	{"id": "curas", "text": "Cure-se 3 vezes com o Medidor de Fluxo", "kind": "heal", "goal": 3, "reward": 15},
	{"id": "tecnicas", "text": "Use 5 Técnicas Vetoriais", "kind": "technique", "goal": 5, "reward": 15},
	{"id": "eco", "text": "Recupere moedas do seu Eco", "kind": "echo", "goal": 1, "reward": 20},
	{"id": "altares", "text": "Descanse em 3 Altares do Fluxo", "kind": "altar", "goal": 3, "reward": 10},
	{"id": "revisao", "text": "Acerte 3 Revisões relâmpago", "kind": "review", "goal": 3, "reward": 15},
	{"id": "chefe", "text": "Derrote um chefe", "kind": "boss", "goal": 1, "reward": 25},
]
## Bestiário Vetorial: quantos de cada inimigo o Kael derrotou. O 1º revela o comportamento;
## com `reveal` derrotados, aparece a FÓRMULA que move aquele inimigo.
const BESTIARY := [
	{"name": "Versor", "icon": "seta", "reveal": 3, "desc": "anda sempre na mesma direção, com a mesma rapidez.", "formula": "p = p0 + s·û, com |û| = 1 (s vai e volta)"},
	{"name": "Colinear", "icon": "lamina", "reveal": 3, "desc": "dispara ao longo da reta em que você está.", "formula": "ataca quando y_Kael = y_Colinear (mesma reta)"},
	{"name": "Ortogonal", "icon": "cruz", "reveal": 3, "desc": "anda num quadrado, virando sempre em ângulo reto.", "formula": "u·v = 0 entre trechos: (1,0)·(0,1) = 0"},
	{"name": "Oposto", "icon": "vento", "reveal": 3, "desc": "faz sempre o contrário do seu movimento.", "formula": "v_Oposto = -v_Kael"},
	{"name": "Eco", "icon": "moeda", "reveal": 1, "desc": "guarda as VetorCoins que você perdeu ao cair.", "formula": "moedas do Eco = moedas que você tinha"},
	{"name": "GUARDIAO NULO", "icon": "anel", "reveal": 1, "desc": "o vetor nulo: sem direção, ataca em todas.", "formula": "mire o disparo em v = núcleo - Kael"},
	{"name": "GUARDIA DA FLORESTA", "icon": "seta", "reveal": 1, "desc": "faz brotar raízes e sopra rajadas de folhas.", "formula": "raiz: a + b; folha: v + w"},
	{"name": "LEVIATA ABISSAL", "icon": "vento", "reveal": 1, "desc": "empurra com a corrente e gira as ondas.", "formula": "campo u(x, y); onda R(30 graus)·v"},
	{"name": "COLOSSO DO GELO", "icon": "cruz", "reveal": 1, "desc": "reflete estilhaços em espelhos de gelo.", "formula": "v' = v - 2(v·n)n"},
	{"name": "ARAUTO DAS DUNAS", "icon": "queda", "reveal": 1, "desc": "salta em parábola e multiplica o vento.", "formula": "p(t) = p0 + v0·t + ½·g·t²  e  w' = 3·w"},
	{"name": "ABERRACAO DO PANTANO", "icon": "cruz", "reveal": 1, "desc": "o lodo puxa você para uma reta.", "formula": "proj_d(v) = (v·d)d, com |d| = 1"},
	{"name": "GUARDIAO DO NUCLEO", "icon": "anel", "reveal": 1, "desc": "amplia explosões de lava e ergue gêiseres.", "formula": "raio r' = k·r"},
	{"name": "O ABSOLUTO VETORIAL", "icon": "olho", "reveal": 1, "desc": "distorce a gravidade e reflete vetores com suas cópias.", "formula": "Mv = (-vx, vy), com M = diag(-1, 1)"},
	{"name": "MIRAGEM ESPIRAL", "icon": "orbita", "reveal": 1, "desc": "gira a lâmina, a gravidade e as próprias cópias.", "formula": "órbita p = C + R(ωt)·(rx, ry); lâmina R(θ)·(7, 0)"},
]
var bestiary: Dictionary = {}

## Modos de jogo (escolhidos no Novo Jogo; dá para trocar nas Opções).
const DIFFICULTIES := {
	"facil": {"name": "Fácil", "lives": 5, "enemy_speed": 0.8, "boss_damage": 1.4, "flux_gain": 1.5, "coins": 1.0,
		"tracer_time": 0.0, "crumble": 1.6,
		"desc": "5 vidas, Traçador sem tempo, inimigos mais lentos e chefes mais frágeis. Para aprender com calma."},
	"dificil": {"name": "Difícil", "lives": 3, "enemy_speed": 1.0, "boss_damage": 1.0, "flux_gain": 1.0, "coins": 1.0,
		"tracer_time": 1.3, "crumble": 1.25,
		"desc": "3 vidas. O jogo como foi pensado: pede precisão e paciência."},
	"nulo": {"name": "Nulo", "lives": 1, "enemy_speed": 1.25, "boss_damage": 0.75, "flux_gain": 0.75, "coins": 1.5,
		"desc": "1 vida, inimigos 25% mais rápidos e chefes mais resistentes. VetorCoins x1,5."},
}
const DIFFICULTY_ORDER := ["facil", "dificil", "nulo"]
var difficulty: String = "dificil"
## Fases concluídas em cada modo: {"nulo": {7: true}, ...} (para as conquistas de zerar).
var cleared: Dictionary = {}
## Contadores para as conquistas (inimigos, parries, curas, pulos de parede...).
var stats: Dictionary = {}
## Conquistas liberadas: id -> data (unix).
var achievements: Dictionary = {}
## Enigmas do Fluxo resolvidos: "fase:id" -> true.
var enigmas_solved: Dictionary = {}
signal achievement_unlocked(a: Dictionary)
var _toast: AchievementToast
var quest_progress: Dictionary = {}
var quests_done: Dictionary = {}
signal quest_completed(quest: Dictionary)


## Algo aconteceu no jogo (inimigo derrotado, parry, cura...): avança as missões que contam isso.
func quest_event(kind: String, detail: String = "") -> void:
	stats[kind] = int(stats.get(kind, 0)) + 1
	if kind == "boss" and difficulty == "nulo":
		stats["boss_nulo"] = int(stats.get("boss_nulo", 0)) + 1
	if kind == "kill" and detail != "":
		bestiary[detail] = int(bestiary.get(detail, 0)) + 1
	for q: Dictionary in QUESTS:
		var id: String = q["id"]
		if quests_done.has(id) or q["kind"] != kind:
			continue
		if q.has("detail") and q["detail"] != detail:
			continue
		quest_progress[id] = int(quest_progress.get(id, 0)) + 1
		if int(quest_progress[id]) >= int(q["goal"]):
			quests_done[id] = true
			vetorcoins += int(q["reward"])
			_save()
			quest_completed.emit(q)
	check_achievements()


func diff() -> Dictionary:
	return DIFFICULTIES.get(difficulty, DIFFICULTIES["dificil"])


func set_difficulty(id: String) -> void:
	if DIFFICULTIES.has(id):
		difficulty = id
		_save()


## Quantos Enigmas do Fluxo existem no jogo (as fases com enigma ficam listadas em ENIGMA_LEVELS).
const ENIGMA_LEVELS: Array[int] = [7, 8, 9]
func enigma_total() -> int:
	return ENIGMA_LEVELS.size()


func solve_enigma(level_number: int) -> void:
	if level_number not in ENIGMA_LEVELS or enigmas_solved.has(level_number):
		return
	enigmas_solved[level_number] = true
	check_achievements()
	_save()


## Confere todas as conquistas e libera as que chegaram a 100%.
func check_achievements() -> void:
	for a: Dictionary in Achievements.LIST:
		if not achievements.has(a["id"]) and a["id"] != "platina" and Achievements.progress(self, a) >= 1.0:
			unlock(a["id"])
	var plat := Achievements.by_id("platina")
	if not achievements.has("platina") and Achievements.progress(self, plat) >= 1.0:
		unlock("platina")


func unlock(id: String) -> void:
	var a := Achievements.by_id(id)
	if a.is_empty() or achievements.has(id):
		return
	achievements[id] = int(Time.get_unix_time_from_system())
	_save()
	Achievements.steam_unlock(a["api"])
	achievement_unlocked.emit(a)
	if _toast:
		_toast.show_achievement(a)


## Eco (como a sombra do Hollow Knight): ao perder as 3 vidas, as VetorCoins ficam num Eco no
## último chão seguro daquela fase. {"level", "x", "y", "coins"}; vazio = sem Eco.
var echo: Dictionary = {}
## Moedas ganhas na última fase concluída (para o resumo da íris).
var last_coins: int = 0
## Todas as fases liberadas no menu (pedido do dono para testar); não mexe em estrelas nem recordes.
var unlock_all: bool = false
## Semente fixa dos sorteios das fases (0 = ao acaso). Só o jogador simulado usa, para repetir rodadas.
var rng_seed: int = 0


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	InputSetup.ensure_actions()
	_load()
	_build_overlay()
	_toast = AchievementToast.new()
	add_child(_toast)
	check_achievements.call_deferred()   # libera o que o progresso salvo já merece
	OptionsPanel.apply_saved.call_deferred(get_node_or_null(^"/root/Sfx"))


func _build_overlay() -> void:
	var layer := CanvasLayer.new()
	layer.layer = 100
	add_child(layer)
	_iris = ColorRect.new()
	_iris.set_anchors_preset(Control.PRESET_FULL_RECT)
	_iris.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_iris.material = ShaderMaterial.new()
	_iris.material.shader = IRIS_SHADER
	_iris.material.set_shader_parameter(&"radius", 1.5)
	_iris.visible = false
	layer.add_child(_iris)
	_summary = VBoxContainer.new()
	_summary.position = Vector2(250, 150)
	_summary.custom_minimum_size = Vector2(140, 0)
	_summary.visible = false
	_summary_stars = StarRow.new()
	_summary_stars.custom_minimum_size = Vector2(140, 30)
	_summary_stars.star_size = 10.0
	_summary.add_child(_summary_stars)
	_summary_time = Label.new()
	_summary_time.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_summary_time.add_theme_font_override(&"font", GameFont.title())
	_summary_time.add_theme_font_size_override(&"font_size", 8)
	_summary_time.add_theme_color_override(&"font_color", Color("f2e6c9"))
	_summary.add_child(_summary_time)
	_summary_coins = Label.new()
	_summary_coins.add_theme_font_override(&"font", GameFont.body())
	_summary_coins.add_theme_font_size_override(&"font_size", 8)
	_summary_coins.add_theme_color_override(&"font_color", Color("ffcf5a"))
	_summary_coins.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_summary.add_child(_summary_coins)
	layer.add_child(_summary)


func area_name(n: int) -> String:
	return LEVELS[n - 1].get("area", "") if has_level(n) else ""


func _set_radius(r: float) -> void:
	_iris.material.set_shader_parameter(&"radius", r)


## Kael entrou no Portal: fecha a íris sobre ele, mostra as estrelas e vai para a próxima área.
func travel(next: int, from_uv: Vector2, stars: int, time: float) -> void:
	if _busy or not has_level(next):
		return
	_busy = true
	AudioManager.fx("portal")
	_iris.visible = true
	_iris.material.set_shader_parameter(&"center", from_uv)
	var tw := create_tween()
	tw.tween_method(_set_radius, 1.4, 0.0, 0.65).set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_IN)
	await tw.finished
	_summary_stars.filled = stars
	_summary_stars.animate = true
	_summary_time.text = Hud.format_time(time)
	_summary_coins.text = ("+%d VetorCoins" % last_coins) if last_coins > 0 else ""
	_summary.visible = true
	await get_tree().create_timer(1.1).timeout
	_summary.visible = false
	arriving = true
	get_tree().change_scene_to_file(LEVELS[next - 1]["scene"])


## Chamado pela fase nova: abre a íris sobre o ponto onde Kael aparece.
func open_from(uv: Vector2) -> void:
	_iris.visible = true
	_iris.material.set_shader_parameter(&"center", uv)
	_set_radius(0.0)
	var tw := create_tween()
	tw.tween_interval(0.15)
	tw.tween_method(_set_radius, 0.0, 1.4, 0.8).set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_OUT)
	await tw.finished
	_iris.visible = false
	arriving = false
	_busy = false


func has_level(n: int) -> bool:
	return n >= 1 and n <= LEVELS.size()


func is_unlocked(n: int) -> bool:
	return n == 1 or unlock_all or best_stars.has(n - 1)


func total_stars() -> int:
	var t := 0
	for v: int in best_stars.values():
		t += v
	return t


## Registra uma conclusão e devolve o recorde (melhor tempo) da fase.
func record(n: int, time: float, stars: int) -> float:
	if not best_time.has(n) or time < best_time[n]:
		best_time[n] = time
	best_stars[n] = maxi(best_stars.get(n, 0), stars)
	if not cleared.has(difficulty):
		cleared[difficulty] = {}
	cleared[difficulty][n] = true
	_save()
	check_achievements()
	return best_time[n]


func has_skill(id: String) -> bool:
	return skills.has(id)


## Loja de habilidades liberada (vencer a fase 6 libera as habilidades e as compras).
func shop_unlocked() -> bool:
	return unlock_all or best_stars.has(SHOP_UNLOCK_LEVEL)


func add_coins(n: int) -> void:
	vetorcoins += maxi(n, 0)
	stats["coins"] = int(stats.get("coins", 0)) + maxi(n, 0)
	_save()
	check_achievements()


## Perdeu as 3 vidas: as moedas vão para um Eco (o Eco antigo, se havia, some com o que tinha).
func drop_echo(level_n: int, at: Vector2) -> void:
	if vetorcoins <= 0:
		echo = {}
	else:
		echo = {"level": level_n, "x": at.x, "y": at.y, "coins": vetorcoins}
		vetorcoins = 0
	_save()


## Derrotou o Eco: as moedas voltam.
func recover_echo() -> int:
	var c := int(echo.get("coins", 0))
	vetorcoins += c
	echo = {}
	_save()
	return c


## Troca COINS_PER_POINT VetorCoins por 1 ponto de habilidade.
func exchange_coins() -> bool:
	if vetorcoins < COINS_PER_POINT:
		return false
	vetorcoins -= COINS_PER_POINT
	skill_points += 1
	_save()
	stats["shop"] = int(stats.get("shop", 0)) + 1
	check_achievements()
	return true


func skill_cost(id: String) -> int:
	for sk: Dictionary in SKILLS:
		if sk["id"] == id:
			return int(sk["cost"])
	return 999


## Compra (ou evolui) uma habilidade com pontos de habilidade.
func buy_skill(id: String) -> bool:
	if not shop_unlocked():
		return false
	for sk: Dictionary in SKILLS:
		if sk["id"] == id and not skills.has(id) and skill_points >= sk["cost"] \
				and (not sk.has("requires") or skills.has(sk["requires"])):
			skill_points -= int(sk["cost"])
			skills[id] = true
			_save()
			return true
	return false


func amulet_unlocked(am: Dictionary) -> bool:
	return best_stars.has(am["unlock"])


func emblem_by_id(id: String) -> Dictionary:
	for e: Dictionary in EMBLEMS:
		if e["id"] == id:
			return e
	return {}


func emblem_unlocked(e: Dictionary) -> bool:
	return int(e.get("unlock", 0)) == 0 or best_stars.has(int(e["unlock"]))


func set_emblem(id: String) -> bool:
	var e := emblem_by_id(id)
	if e.is_empty() or not emblem_unlocked(e):
		return false
	emblem = id
	_save()
	return true


func has_charm(id: String) -> bool:
	return equipped.has(id)


func amulet_by_id(id: String) -> Dictionary:
	for am: Dictionary in AMULETS:
		if am["id"] == id:
			return am
	return {}


func notch_cost(id: String) -> int:
	return int(amulet_by_id(id).get("notch", 1))


func notches_used() -> int:
	var t := 0
	for id in equipped:
		t += notch_cost(id)
	return t


## Cabe equipar mais este amuleto (liberado, ainda não equipado e com engastes livres)?
func can_equip(id: String) -> bool:
	var am := amulet_by_id(id)
	return not am.is_empty() and amulet_unlocked(am) and not equipped.has(id) \
		and notches_used() + notch_cost(id) <= notches


func equip_amulet(id: String) -> bool:
	if id == "":
		equipped.clear()
		_save()
		return true
	if not can_equip(id):
		return false
	equipped.append(id)
	_save()
	return true


func unequip_amulet(id: String) -> void:
	equipped.erase(id)
	_save()


## Equipa ou tira (o que o botão da tela de inventário faz).
func toggle_amulet(id: String) -> bool:
	if equipped.has(id):
		unequip_amulet(id)
		return true
	return equip_amulet(id)


## Preço (em pontos) do próximo engaste vendido pelo Sábio Viajante.
func notch_price() -> int:
	return notches - 1


func buy_notch() -> bool:
	if not shop_unlocked() or notches >= MAX_NOTCHES or skill_points < notch_price():
		return false
	skill_points -= notch_price()
	notches += 1
	_save()
	stats["shop"] = int(stats.get("shop", 0)) + 1
	check_achievements()
	return true


## Aplica habilidades e amuleto à fase (valores absolutos: pode chamar de novo).
## Alcance do Traçador (tiles, do Kael ao centro do fragmento): sobe com os níveis do Traçador.
const TRACER_RANGES := {"": 20.0, "tracador_2": 26.0, "tracador_3": 32.0, "tracador_4": 44.0}


func tracer_range() -> float:
	for id: String in ["tracador_4", "tracador_3", "tracador_2"]:
		if has_skill(id):
			return TRACER_RANGES[id]
	return TRACER_RANGES[""]


func apply_upgrades(level: Node) -> void:
	if level.boss and has_skill("lanca_absoluta"):
		level.boss.enable_lance()
	var p: PlayerController = level.player
	p.max_dashes = (2 if has_skill("impulso_duplo") else 1) + (1 if has_charm("orbita") else 0)
	p.dashes_left = p.max_dashes
	p.double_jump_unlocked = has_skill("folego")
	p.dash_speed = 270.0 * (1.25 if has_charm("versor") else 1.0)
	p.dash_time = 0.14 * (1.3 if has_skill("dash_longo") else 1.0)
	p.air_jump_velocity = 300.0 if has_skill("folego_2") else 255.0
	p.parry_window = 0.3 if has_skill("parry_largo") else 0.2
	p.parry_power = 3 if has_charm("espelho") else 2
	p.wind_immune = has_charm("areia")
	# valores ABSOLUTOS: a pausa reaplica isto ao fechar o inventário (antes multiplicava de novo)
	p.max_shot_energy = 8.0 if has_skill("energia") else 6.0
	p.shot_energy = minf(p.shot_energy, p.max_shot_energy)
	p.shot_regen = 0.9 if has_skill("energia") else 0.6
	p.charm_gravity_mult = 0.75 if has_charm("gravitacional") else 1.0
	# emblema: muda o golpe (tamanho, velocidade, combo, cruz, onda)
	var em := emblem if not emblem_by_id(emblem).is_empty() else "versor"
	p.emblem = em
	p.combo_max = 2 if em == "ceifador" else (5 if em == "andarilho" else 3)
	p.cooldown_mult = 1.5 if em == "ceifador" else (0.55 if em == "andarilho" else 1.0)
	p.cross_attack = em == "ortogonal"
	p.wave_attack = em == "resultante"
	var k := 1.5 if has_skill("amplificacao") else 1.0
	k *= 1.7 if em == "ceifador" else (0.85 if em == "andarilho" else 1.0)
	if has_charm("escalar"):
		k *= 1.4
	if has_skill("golpe_longo"):
		k *= 1.2
	p.attack_scale = k
	p.attack_bonus = (1 if has_skill("amplificacao") else 0) + (1 if em == "ceifador" else 0)
	if level.tracer:
		level.tracer.range_tiles = tracer_range()
		level.tracer.powers_unlocked = has_skill("tracador_3")
		var base: float = level.tracer_time_limit
		if base > 0.0:
			base += 3.0 if has_skill("tracador_2") else 0.0
			base *= 1.5 if has_charm("fluxo") else 1.0
		level.tracer.time_limit = 0.0 if level.assist.get("tracador_livre", false) else base


## Bônus de COMEÇO de fase (uma vez só, ao carregar): vidas e cargas extras e o escudo do
## Amuleto Nulo. Ficam fora de apply_upgrades para não somar de novo a cada reaplicação.
func apply_start_bonus(level: Node) -> void:
	level.shield = has_charm("nulo")
	var extra_lives := (1 if has_skill("vida_extra") else 0) + (1 if has_charm("determinante") else 0)
	level.lives += extra_lives
	level.flux_charges += (1 if has_skill("carga_inicial") else 0) + (1 if has_charm("determinante") else 0)


func next_unplayed() -> int:
	for i in range(1, LEVELS.size() + 1):
		if not best_stars.has(i):
			return i
	return 1


func start_level(n: int) -> void:
	if not has_level(n):
		go_menu()
		return
	get_tree().paused = false
	arriving = true
	get_tree().change_scene_to_file(LEVELS[n - 1]["scene"])


func go_menu() -> void:
	get_tree().paused = false
	get_tree().change_scene_to_file(MENU)


func _save() -> void:
	var cfg := ConfigFile.new()
	for n: int in best_time:
		cfg.set_value("fase_%d" % n, "tempo", best_time[n])
		cfg.set_value("fase_%d" % n, "estrelas", best_stars.get(n, 0))
	cfg.set_value("kael", "habilidades", skills.keys())
	cfg.set_value("kael", "amuletos", equipped)
	cfg.set_value("kael", "emblema", emblem)
	cfg.set_value("kael", "engastes", notches)
	cfg.set_value("kael", "todas_liberadas", unlock_all)
	cfg.set_value("kael", "vetorcoins", vetorcoins)
	cfg.set_value("kael", "missoes_prog", quest_progress)
	cfg.set_value("kael", "bestiario", bestiary)
	cfg.set_value("kael", "dificuldade", difficulty)
	cfg.set_value("kael", "zeradas", cleared)
	cfg.set_value("kael", "estatisticas", stats)
	cfg.set_value("kael", "conquistas", achievements)
	cfg.set_value("kael", "enigmas", enigmas_solved)
	cfg.set_value("kael", "missoes_ok", quests_done.keys())
	cfg.set_value("kael", "eco", [echo["level"], echo["x"], echo["y"], echo["coins"]] if not echo.is_empty() else [])
	cfg.set_value("kael", "pontos", skill_points)
	cfg.set_value("kael", "reliquias", relics)
	cfg.set_value("kael", "intro_vista", intro_seen)
	cfg.set_value("kael", "apresentados", introduced.keys())
	cfg.set_value("kael", "baus", opened_chests.keys())
	cfg.save(save_path)


## Abre um baú pela primeira vez: +1 Relíquia (salva). Devolve false se já tinha sido aberto.
func mark_introduced(mob_name: String) -> void:
	introduced[mob_name] = true
	_save()


func mark_intro_seen() -> void:
	intro_seen = true
	_save()


func open_chest(id: String) -> bool:
	if opened_chests.has(id):
		return false
	opened_chests[id] = true
	relics += 1
	_save()
	return true


func _load() -> void:
	var cfg := ConfigFile.new()
	if cfg.load(save_path) != OK:
		return
	for id in cfg.get_value("kael", "habilidades", []):
		skills[id] = true
	notches = int(cfg.get_value("kael", "engastes", 3))
	emblem = str(cfg.get_value("kael", "emblema", "versor"))
	equipped.clear()
	for id in cfg.get_value("kael", "amuletos", []):
		equipped.append(str(id))
	var old: String = str(cfg.get_value("kael", "amuleto", ""))   # save antigo: um amuleto só
	if old != "" and equipped.is_empty():
		equipped.append(old)
	relics = int(cfg.get_value("kael", "reliquias", 0))
	intro_seen = bool(cfg.get_value("kael", "intro_vista", false))
	introduced.clear()
	for k in cfg.get_value("kael", "apresentados", []):
		introduced[str(k)] = true
	unlock_all = bool(cfg.get_value("kael", "todas_liberadas", false))
	vetorcoins = int(cfg.get_value("kael", "vetorcoins", 0))
	quest_progress = cfg.get_value("kael", "missoes_prog", {})
	bestiary = cfg.get_value("kael", "bestiario", {})
	if bestiary.has("COLOSSO FRATURADO"):
		bestiary["ARAUTO DAS DUNAS"] = int(bestiary.get("ARAUTO DAS DUNAS", 0)) + int(bestiary["COLOSSO FRATURADO"])
		bestiary.erase("COLOSSO FRATURADO")
	difficulty = str(cfg.get_value("kael", "dificuldade", "dificil"))
	cleared = cfg.get_value("kael", "zeradas", {})
	stats = cfg.get_value("kael", "estatisticas", {})
	achievements = cfg.get_value("kael", "conquistas", {})
	enigmas_solved = cfg.get_value("kael", "enigmas", {})
	for id in cfg.get_value("kael", "missoes_ok", []):
		quests_done[id] = true
	var e: Array = cfg.get_value("kael", "eco", [])
	echo = {"level": int(e[0]), "x": float(e[1]), "y": float(e[2]), "coins": int(e[3])} if e.size() == 4 else {}
	skill_points = int(cfg.get_value("kael", "pontos", 0))
	for id in cfg.get_value("kael", "baus", []):
		opened_chests[id] = true
	for section in cfg.get_sections():
		if not section.begins_with("fase_"):
			continue
		var n := section.trim_prefix("fase_").to_int()
		best_time[n] = float(cfg.get_value(section, "tempo", 0.0))
		best_stars[n] = int(cfg.get_value(section, "estrelas", 0))
