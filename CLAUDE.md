# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

- **Project Name**: 贪吃蛇大作战 (Snake Battle)
- **Type**: Cross-platform desktop/mobile game
- **Framework**: PyQt5 5.15.2
- **Database**: SQLite (local storage)
- **Target Platforms**: Windows (initial), Android/iOS (future)
- **Language**: Python

## Architecture

PyQt5-based game with layered architecture:
- **UI Layer**: Qt widgets (menus, game canvas, settings panels)
- **Game Engine**: Core logic (snake movement, collision detection, scoring, modes)
- **Data Layer**: SQLite database for persistence
- **Config Layer**: Settings management

## Key Documentation

- `SPEC.md` - Complete requirement specification
- `DEVELOPMENT_PLAN.md` - 10-iteration development timeline (~181h total)
- `PRIORITY_PLAN.md` - Task priorities (P0/P1/P2)

## Running the Project

```bash
# Install dependencies
pip install PyQt5==5.15.2

# Run the game
python main.py
```

## Iteration Roadmap

| Version | Focus |
|---------|-------|
| v0.1 | Core game playable (T001-T013) |
| v0.2 | Multiple modes, data storage |
| v0.3 | UI styling, themes, visual effects |
| v0.4 | Props, skins, daily tasks |
| v0.5 | Audio, leaderboard, achievements |
| v1.0 | First release |
| v1.1-v2.0 | Multiplayer, cloud sync, themes |

## Development Principles

1. Each iteration must produce a playable game
2. Fix bugs before adding new features
3. Weekly iteration cycles
4. Cross-platform design (separate UI/logic for future mobile ports)

## Current Status

Project in planning phase. No source code yet. Start from iteration 1 (v0.1):
- T001: PyQt5 project structure, main window
- T002: Logging and exception handling
- T003: Game main loop
- T004: SQLite connection
- T005-T013: Core game engine and basic UI
