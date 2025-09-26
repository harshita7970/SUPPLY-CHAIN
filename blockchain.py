import hashlib
import datetime
import json

class Blockchain:
    def __init__(self):
        self.chain = []
        # Create Genesis Block
        self.create_block(proof=1, previous_hash='0', data={'info': 'Genesis Block'})

    def create_block(self, proof, previous_hash, data):
        """
        Creates a new block in the blockchain
        """
        block = {
            'index': len(self.chain) + 1,
            'timestamp': str(datetime.datetime.now()),
            'proof': proof,
            'previous_hash': previous_hash,
            'data': data
        }
        self.chain.append(block)
        return block

    def get_previous_block(self):
        return self.chain[-1]

    def proof_of_work(self, previous_proof):
        """
        Simple proof-of-work algorithm: find a number new_proof such that
        hash(new_proof^2 - previous_proof^2) starts with '0000'
        """
        new_proof = 1
        check_proof = False
        while not check_proof:
            hash_operation = hashlib.sha256(str(new_proof**2 - previous_proof**2).encode()).hexdigest()
            if hash_operation[:4] == '0000':
                check_proof = True
            else:
                new_proof += 1
        return new_proof

    def hash(self, block):
        """
        Returns SHA-256 hash of a block
        """
        encoded_block = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(encoded_block).hexdigest()

    def is_chain_valid(self):
        """
        Validates the blockchain
        """
        for i in range(1, len(self.chain)):
            prev_block = self.chain[i-1]
            curr_block = self.chain[i]

            # Check hash linkage
            if curr_block['previous_hash'] != self.hash(prev_block):
                return False

            # Check proof-of-work
            prev_proof = prev_block['proof']
            curr_proof = curr_block['proof']
            hash_operation = hashlib.sha256(str(curr_proof**2 - prev_proof**2).encode()).hexdigest()
            if hash_operation[:4] != '0000':
                return False
        return True
