# Qt threads, QObjects and signals - official standards

> Entries taken from the official Qt 6 documentation on threads and QObjects (doc.qt.io; the C++ pages, which the Qt for Python documentation links to for this topic, apply to PySide6 classes of the same name). Cited by plan sub-tasks (`@references/rules/plan.md` § 4) as `standards/pyside6-threads-signals.md` § `<ID>`; read the cited entry only, never the whole file. The rules win: when an entry says `Rule:`, apply the rule section. Version and check date: `standards/INDEX.md`.

### QT-01 - Widgets only in the main thread

GUI classes (`QWidget` and its subclasses) can only be used from the main thread.

- Source: https://doc.qt.io/qt-6/threads-qobject.html#qobject-reentrancy
- [vérif 2026-12-06]
- Rule: `@references/rules/mvc.md` § Separation of responsibilities

### QT-02 - Long work in a worker thread

Put time-consuming operations in a separate worker thread and show the results in the main thread, so the main thread's event loop never freezes.

- Source: https://doc.qt.io/qt-6/threads-qobject.html#qobject-reentrancy
- [vérif 2026-12-06]

### QT-03 - Children live in their parent's thread

A child `QObject` must be created in the thread where its parent was created; never pass the `QThread` object as the parent of an object created in that thread.

- Source: https://doc.qt.io/qt-6/threads-qobject.html#qobject-reentrancy
- [vérif 2026-12-06]

### QT-04 - Thread affinity and `moveToThread`

A `QObject` lives in the thread that created it; `moveToThread()` changes the thread affinity of an object and its children, and an object that has a parent cannot be moved.

- Source: https://doc.qt.io/qt-6/threads-qobject.html#per-thread-event-loop
- [vérif 2026-12-06]

### QT-05 - `deleteLater` across threads

Deleting a `QObject` from a thread other than the one that owns it is unsafe: use `deleteLater()`.

- Source: https://doc.qt.io/qt-6/threads-qobject.html#per-thread-event-loop
- [vérif 2026-12-06]

### QT-06 - An event loop delivers queued work

If no event loop runs in a thread, events (queued slot calls and `deleteLater()` included) are not delivered to the objects living in it.

- Source: https://doc.qt.io/qt-6/threads-qobject.html#per-thread-event-loop
- [vérif 2026-12-06]

### QT-07 - `QObject` is not thread-safe

`QObject` and all its subclasses are not thread-safe: shared state accessed from several threads needs a mutex, and slots on a `QThread` subclass are generally unsafe unless the members they use are protected.

- Source: https://doc.qt.io/qt-6/threads-qobject.html#accessing-qobject-subclasses-from-other-threads
- [vérif 2026-12-06]

### QT-08 - Connection types across threads

The default `AutoConnection` behaves as a direct connection when the signal is emitted in the receiver's thread and as a queued connection otherwise; a queued slot runs in the receiver's thread when control returns to its event loop.

- Source: https://doc.qt.io/qt-6/threads-qobject.html#signals-and-slots-across-threads
- [vérif 2026-12-06]

### QT-09 - No direct connection across threads

A direct connection between a sender and a receiver that live in different threads is unsafe when the receiver's thread runs an event loop: keep the default connection, or a queued one.

- Source: https://doc.qt.io/qt-6/threads-qobject.html#signals-and-slots-across-threads
- [vérif 2026-12-06]

### QT-10 - Reentrant and thread-safe only

A function or class that is not documented as thread-safe or reentrant must not be used from different threads.

- Source: https://doc.qt.io/qt-6/threads-reentrancy.html
- [vérif 2026-12-06]
