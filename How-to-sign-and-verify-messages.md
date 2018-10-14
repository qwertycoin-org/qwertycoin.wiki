# How to sign a message with my public Qwertycoin address and verify it using the cli / gui ?

## Sign & Verify using the cli simplewallet

You can sign a message using the cli sign_message command like this

`sign_message <"Your message">`

The signature will be printed to the screen. You may then provide this signature to someone else to verify. The command to verify is

`verify_message <"Your message">	<address> <signature>`

Valid signature from <address>

Error: Invalid signature from <address>