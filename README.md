# Orcraft tutorial suite

The test suite the [Orcraft tutorial](https://orcraft.app/tutorial/) builds, step by step, against the Maze application. Every code example on the tutorial pages appears here, so you can follow along in the same project, run it and inspect what happens.

## About Orcraft

[Orcraft](https://orcraft.app) is the platform for test development and orchestration that lets you and your AI agents run the entire testing operation.

![Orcraft's charts of a test run, on a laptop in a lab](https://raw.githubusercontent.com/GMCoreAI/orcraft/main/assets/orcraft-charts-lab.png)

You and your AI agents write the test logic, in plain Python. The Orcraft framework takes care of the rest: the GUI, the configuration, the machines the tests run on, getting the code to them, the logs, the results and the CI run.

Install with:

```
pip install orcraft
```

[Watch the demo](https://orcraft.app/demo/) · [Getting started](https://orcraft.app/setup/getting-started/)

## Groups

- Intro
- Basic Configuration Parameters
- Advanced Configuration Parameters
- Statuses and Results
- Structure and Lifecycle
- Endpoints
- Manual Flows

The entry point is `test_suite_tutorial.py`.

## Using it

1. Install Orcraft and add this suite to the controller as the [Getting started](https://orcraft.app/setup/getting-started/) guide shows.
2. Download the Maze application releases the tutorial names, as the [Maze application](https://orcraft.app/tutorial/maze-application/) page shows. Some tests fetch the release list from the public GitHub API themselves.
3. Register the endpoints the tutorial asks for, see [Adding endpoints](https://orcraft.app/setup/endpoints/).

## License

MIT, see [LICENSE](LICENSE).

## Support

Ask any question, report an issue, request a feature: support@orcraft.app.
