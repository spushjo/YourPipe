# F-NNN: title of the feature

One page, written before the code of a high-risk feature and read by whoever reviews it. It says how, and why this way. What the feature must do stands in the specification: name the rules by their numbers, don't repeat them. Delete these lines and every heading you have nothing to say under.

## What makes it hard

The one or two things that could go wrong with harm, in two sentences.

## How it works

The path from the request to the stored row and back, in five to ten steps. Name the modules, the tables, the calls and events between them. A diagram if more than two parts take turns.

## What it stores

New tables and columns, which of them may only grow, and what the version now running does with the new schema.

## When something goes wrong

| What happens | What the user sees | What is stored |
| --- | --- | --- |
| the request comes twice | | |
| two people do it at once | | |
| the process dies between two steps | | |
| it names a record of another organisation | | |

## What was weighed

The other way that was possible, and why it lost. One sentence each. If it decides more than this feature, it is an ADR.

## How it is proven

The rules and invariants this touches, each with the test that would fail.
