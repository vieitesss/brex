// Draws text with a Blood release's own code and checks each fix brex's fork makes, by result and
// not by source, because Blood may fix the same thing in another way. See tools/blood-release.
//
// Exits 0 when all are fixed, 1 when one isn't and 2 when a font the check needs isn't installed.
#include <stdbool.h>
#include <stdio.h>
#include <string.h>
#include <strings.h>
#include <fontconfig/fontconfig.h>
#include "pkg/ui/linux/ui_linux.h"

#define TERMINAL_FONT "Terminess Nerd Font Mono" // fixed-width, with bitmaps at 14 and 16 pixels
#define TERMINAL_FACE 16u
#define SANS_FACE     0u
#define DRAWN_CAP     16u
#define NO_SUCH_FACE  999

typedef struct {
    uint32_t  count;
    GlyphInst glyphs[DRAWN_CAP];
} Drawn;

static Drawn draw(UiText *t, const char *text, uint8_t face, uint32_t size) {
    Drawn d = { 0 };
    ClipRect clips[4];
    uint32_t clip_count = 0u, len = (uint32_t)strlen(text);
    TextRun run = {
        .rect = { 0.0f, 0.0f, 500.0f, 40.0f }, .clip = { 0.0f, 0.0f, 500.0f, 40.0f },
        .byte_len = len, .size_milli = (uint16_t)(size * SIZE_UNIT), .face = face,
        .rgba = { 255, 255, 255, 255 },
    };
    d.count = ui_text_shape(t, &run, 1u, (const uint8_t *)text, len, false, d.glyphs, 0u, DRAWN_CAP, clips, &clip_count, 4u, 0u);
    return d;
}

// Two characters no font was found for are the same empty box, from one place in the atlas.
static bool drawn_apart(UiText *t, const char *a, const char *b, uint8_t face) {
    Drawn x = draw(t, a, face, 14u), y = draw(t, b, face, 14u);
    if (x.count != 1u || y.count != 1u) return false;
    return x.glyphs[0].uv_pos[0] != y.glyphs[0].uv_pos[0] || x.glyphs[0].uv_pos[1] != y.glyphs[0].uv_pos[1];
}

// How far 'text' moves the letter after it.
static float advance(UiText *t, const char *text) {
    char line[16];
    snprintf(line, sizeof(line), "%sH", text);
    Drawn alone = draw(t, "H", TERMINAL_FACE, 20u);
    Drawn before = draw(t, text, TERMINAL_FACE, 20u);
    Drawn after = draw(t, line, TERMINAL_FACE, 20u);
    if (alone.count != 1u || after.count != before.count + 1u) return 0.0f;
    return after.glyphs[before.count].pos[0] - alone.glyphs[0].pos[0];
}

static bool draws_missing_characters(UiText *t) {
    return drawn_apart(t, "苹", "果", SANS_FACE);
}

static bool draws_bitmap_fonts(UiText *t) {
    const uint32_t sizes[2] = { 14u, 16u };
    for (int i = 0; i < 2; i++) {
        Drawn d = draw(t, "H", TERMINAL_FACE, sizes[i]);
        // A capital is about 0.6 of the size: less than half means the size unit is wrong.
        if (d.count != 1u || (float)d.glyphs[0].size[1] < (float)sizes[i] * 0.5f) return false;
    }
    return true;
}

// Fixed-width fonts differ a little in width, so a borrowed character may pass its cell by a
// quarter. One from a proportional font takes half a cell more, or a whole one.
static bool fits_terminal_cells(UiText *t) {
    float cell = advance(t, "M"), borrowed = advance(t, "✻");
    return drawn_apart(t, "✻", "✶", TERMINAL_FACE) && cell > 0.0f && borrowed > 0.0f && borrowed <= cell * 1.25f;
}

// A Chinese character borrows a proportional font, which may also have the next character, so a
// borrowed one after it can leave the terminal's cell.
static bool fits_terminal_cells_after_chinese(UiText *t) {
    float cell = advance(t, "M"), borrowed = advance(t, "中⎿") - advance(t, "中");
    return drawn_apart(t, "⎿", "✶", TERMINAL_FACE) && cell > 0.0f && borrowed > 0.0f && borrowed <= cell * 1.25f;
}

// In right-to-left text the first word sits on the right. The first word here is wider, so the
// two words are told apart by their width when their letters come from a fallback font. Two
// spaces keep the gap between them wider than any gap inside a word.
static bool keeps_rtl_word_order(UiText *t) {
    Drawn d = draw(t, "مرحبا  بك", TERMINAL_FACE, 20u);
    if (d.count < 2u || d.count > DRAWN_CAP) return false;

    float xs[DRAWN_CAP];
    for (uint32_t i = 0; i < d.count; i++) xs[i] = (float)d.glyphs[i].pos[0];
    for (uint32_t i = 1u; i < d.count; i++) {
        float x = xs[i];
        uint32_t j = i;
        while (j > 0u && xs[j - 1u] > x) {
            xs[j] = xs[j - 1u];
            j--;
        }
        xs[j] = x;
    }

    uint32_t split = 1u;
    float gap = xs[1] - xs[0];
    for (uint32_t i = 2u; i < d.count; i++) {
        if (xs[i] - xs[i - 1u] > gap) {
            gap = xs[i] - xs[i - 1u];
            split = i;
        }
    }
    float left = xs[split - 1u] - xs[0];
    float right = xs[d.count - 1u] - xs[split];
    return drawn_apart(t, "م", "ر", TERMINAL_FACE) && right > left;
}

// Each emoji is a glyph of its own, and one joined from several, a woman at a computer, is one too.
static bool draws_emoji(UiText *t) {
    Drawn joined = draw(t, "👩‍💻", TERMINAL_FACE, 20u);
    return drawn_apart(t, "🚀", "🎉", TERMINAL_FACE) && joined.count == 1u;
}

// The file of an installed font that matches 'pattern'.
static bool installed(const char *pattern, char *path, size_t cap) {
    FcPattern *pat = FcNameParse((const FcChar8 *)pattern);
    FcObjectSet *want = FcObjectSetBuild(FC_FILE, (char *)NULL);
    FcFontSet *set = FcFontList(NULL, pat, want);
    FcChar8 *file = NULL;
    bool found = set && set->nfont > 0 && FcPatternGetString(set->fonts[0], FC_FILE, 0, &file) == FcResultMatch;
    if (found) snprintf(path, cap, "%s", (const char *)file);
    if (set) FcFontSetDestroy(set);
    FcObjectSetDestroy(want);
    FcPatternDestroy(pat);
    return found;
}

// A collection's file and the place in it of a face after the first.
static bool later_face(char *path, size_t cap, int *index) {
    FcPattern *pat = FcPatternCreate();
    FcObjectSet *want = FcObjectSetBuild(FC_FILE, FC_INDEX, (char *)NULL);
    FcFontSet *set = FcFontList(NULL, pat, want);
    bool found = false;
    for (int i = 0; set && i < set->nfont && !found; i++) {
        FcChar8 *file = NULL;
        // The high 16 bits number a variable font's instances.
        if (FcPatternGetString(set->fonts[i], FC_FILE, 0, &file) != FcResultMatch ||
            FcPatternGetInteger(set->fonts[i], FC_INDEX, 0, index) != FcResultMatch || *index < 1 || *index > 0xFFFF) continue;
        snprintf(path, cap, "%s", (const char *)file);
        found = true;
    }
    if (set) FcFontSetDestroy(set);
    FcObjectSetDestroy(want);
    FcPatternDestroy(pat);
    return found;
}

static bool takes_face(UiText *t, const char *path, int index) {
    char spec[1100];
    snprintf(spec, sizeof(spec), "%s#%d", path, index);
    return ui_text_register_face(t, TERMINAL_FACE, (const uint8_t *)spec, strlen(spec), 0u);
}

// The face asked for is opened, and one the file doesn't have isn't.
static bool opens_later_faces(UiText *t, const char *path, int index) {
    return takes_face(t, path, index) && !takes_face(t, path, NO_SUCH_FACE);
}

static bool report(const char *what, bool fixed) {
    printf("%s: %s\n", fixed ? "fixed  " : "missing", what);
    return fixed;
}

int main(void) {
    FcInit();
    char terminal[1024], other[1024];
    const char *needed[7] = {
        TERMINAL_FONT ":style=Regular",
        ":charset=82f9 679c:scalable=true",
        ":charset=273b 2736:spacing=100:scalable=true",
        ":charset=4e2d:scalable=true",
        ":charset=23bf:spacing=100:scalable=true",
        ":charset=627 628 62d 631 643 645:scalable=true",
        ":charset=1f680 1f389:color=true",
    };
    for (int i = 0; i < 7; i++) {
        if (!installed(needed[i], i == 0 ? terminal : other, sizeof(other))) {
            printf("can't tell: no installed font matches %s\n", needed[i]);
            return 2;
        }
    }

    char collection[1024];
    int index = 0;
    if (!later_face(collection, sizeof(collection), &index)) {
        puts("can't tell: no installed font collection has a face after its first");
        return 2;
    }

    UiText *t = ui_text_create(1.0f);
    if (!t) {
        puts("can't tell: Blood's text code didn't start");
        return 2;
    }
    (void)ui_text_begin_frame(t);
    if (!ui_text_register_face(t, TERMINAL_FACE, (const uint8_t *)terminal, strlen(terminal), 0u)) {
        puts("can't tell: Blood didn't take the font " TERMINAL_FONT);
        return 2;
    }

    bool all = report("characters a font lacks come from other fonts", draws_missing_characters(t));
    all &= report("text draws at every size with bitmap fonts", draws_bitmap_fonts(t));
    all &= report("borrowed characters fit a terminal's cells", fits_terminal_cells(t));
    all &= report("a borrowed character fits its cell after a Chinese character", fits_terminal_cells_after_chinese(t));
    all &= report("right-to-left words keep their order when their letters are borrowed", keeps_rtl_word_order(t));
    all &= report("emoji draw from a color font", draws_emoji(t));
    // Last, as it takes the terminal's face for itself.
    all &= report("a font after the first in its collection file can be chosen", opens_later_faces(t, collection, index));
    ui_text_destroy(t);
    return all ? 0 : 1;
}
