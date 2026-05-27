#include <stdio.h>

struct RenderParams {
    float color[3];
    int gameIndex;
};

struct GameEntity {
    char name[64];
    int index;
    RenderParams renderParams;
    GameEntity *next, *prev;
};

struct Game {
    GameEntity *entities[1024];
};
Game game;

void badfunc(GameEntity *entity) {
    entity->renderParams.color[2] += 1e-3f;
}

int main() {
    const int N = 1000;
    for (int i = 0; i < N; i++) {
        GameEntity *gent = game.entities[i] = new GameEntity();
        RenderParams params = {};
        params.color[0] = (i % 10) / 10.0f;
        params.color[1] = (i / 10) / 100.0f;
        params.color[2] = 0.3f;
        params.gameIndex = i;
        gent->index = i;
        sprintf(gent->name, "my_entity_%d", i);
        gent->renderParams = params;
    }
    for (int i = 0; i < N; i++) {
        GameEntity *l = game.entities[i];
        GameEntity *r = game.entities[(i + 1) % N];
        l->next = r;
        r->prev = l;
    }
    for (int i = 0; i < N; i++) {
        badfunc(game.entities[i]);
    }
    return 0;
}
