"""Codex-facing invariants: no raw local prompt or restored output on stdout."""
import json
from types import SimpleNamespace

from sdg import cli


def test_private_result_file_is_0600_and_stdout_has_no_content(tmp_path, capsys):
    secret = "CNP 2850512123456"
    out = tmp_path / "result.txt"

    cli._emit_protocol_result(
        {"status": "done", "protocol_id": "test", "output": secret}, str(out))

    public = json.loads(capsys.readouterr().out)
    assert out.read_text() == secret
    assert secret not in json.dumps(public)
    assert public["output_path"] == str(out)
    assert out.stat().st_mode & 0o777 == 0o600


def test_resume_with_out_does_not_echo_restored_output(
        tmp_path, monkeypatch, capsys):
    from sdg.protocols import engine

    ai_output = tmp_path / "ai.txt"
    ai_output.write_text("pseudonymous model output")
    result = tmp_path / "restored.txt"
    secret = "restored CNP 2850512123456"
    monkeypatch.setattr(
        engine, "resume",
        lambda session, output: {"status": "done", "output": secret})
    args = SimpleNamespace(protocol_cmd="resume", session="s",
                           output=str(ai_output), out=str(result))

    assert cli._cmd_protocol(args) == 0
    stdout = capsys.readouterr().out
    assert secret not in stdout
    assert result.read_text() == secret


def test_protocol_run_refuses_to_emit_ai_local_prompt(
        tmp_path, monkeypatch, capsys):
    from sdg.protocols import engine

    source = tmp_path / "source.txt"
    source.write_text("opaque")
    secret = "raw local prompt CNP 2850512123456"
    monkeypatch.setattr(
        engine, "run",
        lambda *a, **k: {"status": "need_ai", "action": "ai_local",
                         "prompt": secret})
    args = SimpleNamespace(protocol_cmd="run", id="hr-cv-screening",
                           file=str(source), session="s", locale="ro_RO",
                           param=None, csv=False, channel="cli")

    assert cli._cmd_protocol(args) == 2
    captured = capsys.readouterr()
    assert secret not in captured.out
    assert secret not in captured.err
    assert "local-run" in captured.err
