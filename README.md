# Python Design Patterns (A-Z)

This repository is a hands-on Python practice project for core software design patterns.
Each file demonstrates one pattern with a small, runnable example.

## What This Project Covers

This repo includes examples from the three major pattern groups:

- Creational patterns: how objects are created.
- Structural patterns: how classes/objects are composed.
- Behavioral patterns: how objects communicate and share responsibilities.

## A-Z File Guide

| File | Pattern | What It Demonstrates |
|---|---|---|
| `abstract_factory.py` | Abstract Factory | Creating families of related objects (`FrenchRestaurant`, `AmericanRestauran`) through one factory. |
| `adapter.py` | Adapter | Bridging incompatible interfaces between display-style data and database-style data. |
| `bridge.py` | Bridge | Separating abstraction (`Remote`) from implementation (`Radio`, `TV`) so both can vary independently. |
| `builder.py` | Builder | Step-by-step object construction with `NetworkServiceBuilder`. |
| `builder2.py` | Builder (constructor style) | Building the same type of object using optional constructor arguments. |
| `chain_of_responsibility.py` | Chain of Responsibility | Passing a request through linked handlers (`AuthenticationHeader`, `ContentTypeHeader`, `BodyPauloader`). |
| `command.py` | Command | Encapsulating requests as objects (`OrderAddCommand`, `OrderPayComman`) and executing via `CommandProcessor`. |
| `composite.PY` | Composite | Treating individual items (`Equipment`) and grouped items (`Composite`) uniformly. |
| `decorator.py` | Decorator | Extending behavior of a coffee machine without changing the original class. |
| `facade.py` | Facade | Providing a simple API (`UserRepository`) over a more complex subsystem (`ComplexSytemStore`). |
| `factory_method.py` | Factory Method | Producing concrete outputs (currencies) through factory subclasses. |
| `fly_weight.py` | Flyweight | Sharing object data to reduce memory usage in many similar objects (fighters by rank). |
| `interpreter.py` | Interpreter | Building expression objects (`Add`, `Subtract`, `Multiply`, `Divide`) and evaluating math statements. |
| `iterator.py` | Iterator | Traversing collections with forward and reverse iterators. |
| `mediator.py` | Mediator | Centralizing object communication through `Mediator` instead of direct peer-to-peer calls. |
| `memento.py` | Memento | Capturing and restoring object state snapshots with `Memento`, `Originator`, and `Caretaker`. |
| `naiveSingleton.py` | Singleton (naive) | Basic singleton metaclass version without thread-safety lock. |
| `observer.py` | Observer | Event subscription/notification model (`EventManager`, listeners like `EmailNotification`, `Logger`). |
| `prototype.py` | Prototype | Copying existing objects to create new ones quickly (`copy.copy`). |
| `proxy.py` | Proxy | Adding access control/lazy loading behavior in front of `RealImage`. |
| `state.py` | State | Switching runtime behavior by changing state objects (`WelcomeScreenstate`, `Playing_state`, etc.). |
| `thread_safe_singleton.py` | Singleton (thread-safe) | Singleton with locking to avoid race conditions under multithreading. |

## How To Run

Run any example file directly:

```powershell
python abstract_factory.py
python observer.py
python interpreter.py
```

If you use a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python state.py
```

## Suggested Learning Order

1. Start with creational patterns: `factory_method.py`, `abstract_factory.py`, `builder.py`, `prototype.py`, `naiveSingleton.py`, `thread_safe_singleton.py`.
2. Move to structural patterns: `adapter.py`, `bridge.py`, `composite.PY`, `decorator.py`, `facade.py`, `fly_weight.py`, `proxy.py`.
3. Finish with behavioral patterns: `observer.py`, `command.py`, `iterator.py`, `mediator.py`, `memento.py`, `state.py`, `chain_of_responsibility.py`, `interpreter.py`.

## Notes

- The code is intentionally simple for learning and experimentation.
- Some files use simplified naming or educational shortcuts to keep pattern ideas clear.
