# machemizikApi

## Regression checks

The preview serializer retains its historical string field and formats minutes:seconds from audio metadata. The authorized file serializer still returns numeric milliseconds. Verify player integration before release.

In a clean Python 3.12 environment:

```sh
python -m compileall -q mizik
python -m unittest discover -s checks -v
```
