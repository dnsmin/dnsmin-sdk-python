# DNSMin Python SDK

DNSMin Python SDK provides a convenient way to consume the features of the DNSMin API

## Branch Status

| Branch  | CodeQL                                                                                                                                                                                                           | Build                                                                                                                                                                                      |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `dev`   | [![CodeQL](https://github.com/dnsmin/dnsmin-sdk-python/actions/workflows/codeql-analysis.yml/badge.svg?branch=dev)](https://github.com/dnsmin/dnsmin-sdk-python/actions/workflows/codeql-analysis.yml) | [![Build](https://github.com/dnsmin/dnsmin-sdk-python/actions/workflows/build.yml/badge.svg?branch=dev)](https://github.com/dnsmin/dnsmin-sdk-python/actions/workflows/build.yml)          |
| `0.1.0` | [![CodeQL](https://github.com/dnsmin/dnsmin-sdk-python/actions/workflows/codeql-analysis.yml/badge.svg?branch=release/0.2.0)](https://github.com/dnsmin/dnsmin-sdk-python/actions/workflows/codeql-analysis.yml) | [![Build](https://github.com/dnsmin/dnsmin-sdk-python/actions/workflows/build.yml/badge.svg?branch=release/0.1.0)](https://github.com/dnsmin/dnsmin-sdk-python/actions/workflows/build.yml) |

## Table of Contents

- [Branch Status](#branch-status)
- [TL;DR](#tldr)
- [Installation](#installation)
- [Project Documentation](#project-documentation)
    - [Project Information](#project-information)
    - [Contributing](#contributing)
- [Security Policy](#security-policy)
- [Support Policy](#support-policy)
- [Code of Conduct](#code-of-conduct)
- [License](#license)
- [Donate](#donate)

## TL;DR

With this SDK, you can easily access and manipulate your DNSMin data and configuration.

```python
from dnsmin import ApiClient

# Define your API URL and client credentials
base_url = 'https://your.dnsmin-installation.com/api'
token_url = 'https://your.dnsmin-installation.com/api/token'
client_id = 'CLIENT-UUID-HERE'
client_secret = 'CLIENT-SECRET-HERE'

# Instantiate API client with appropriate configuration
api_client = ApiClient(base_url=base_url, token_url=token_url, client_id=client_id, client_secret=client_secret)

# Retrieve all users
users = api_client.auth.users.list()

# Retrieve all authoritative zones available to the given client credentials
authoritative_zones = api_client.zones.authoritative.list()
```

Looking for an asynchronous version? Here you go:

```python
from dnsmin import AsyncApiClient

# Define your API URL and client credentials
base_url = 'https://your.dnsmin-installation.com/api'
token_url = 'https://your.dnsmin-installation.com/api/token'
client_id = 'CLIENT-UUID-HERE'
client_secret = 'CLIENT-SECRET-HERE'

# Instantiate API client with appropriate configuration
api_client = AsyncApiClient(base_url=base_url, token_url=token_url, client_id=client_id, client_secret=client_secret)

# Retrieve all users
users = await api_client.auth.users.list()

# Retrieve all authoritative zones available to the given client credentials
authoritative_zones = await api_client.zones.authoritative.list()
```

For a much better explanation of all the features you see here, please see
the [Feature Documentation](./docs/wiki/project/features.md).

## Installation

**Notice! This requires Python 3.12+**

To install the Python package, run the following command in your Python environment:

```bash
python3 -m pip install dnsmin
```

The PyPi package is automatically built and published to the PyPi repository for each release. If you want to install
a release from the source, run the following commands in your terminal:

```bash
python3 -m pip install --upgrade git+
git clone https://github.com/dnsmin/dnsmin-sdk-python.git
cd dnsmin-sdk-python
git checkout tags/v<release-version> -b release/<release-version>
python3 -m pip install .
```

## Project Documentation

### Project Information

For information about the project such as feature planning, the roadmap, and milestones, then please see the
[Project Information](./docs/wiki/project/README.md) section of the
wiki.

### Contributing

If you're interested in participating in the project design discussions, or you want to actively submit work to the
project then you should check out the
[Contribution Guide](./docs/wiki/contributing/README.md)!

## Security Policy

Please see our [Security Policy](./.github/SECURITY.md).

## Support Policy

Please see our [Support Policy](./docs/wiki/support/README.md).

Looking to chat with someone? Join our [Discord Server](https://discord.azorian.solutions).

## Code of Conduct

Please see our [Code of Conduct](./.github/CODE_OF_CONDUCT.md).

## License

This project is released under the MIT license. For additional information, [see the full license](./LICENSE).

## Donate

Like my work?

<a href="https://www.buymeacoffee.com/AzorianMatt" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-blue.png" alt="Buy Me A Coffee" style="height: 60px !important;width: 217px !important;" ></a>

**Want to sponsor me?** Please visit my organization's [sponsorship page](https://github.com/sponsors/AzorianSolutions).
