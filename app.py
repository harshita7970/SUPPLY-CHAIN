import streamlit as st
from blockchain import Blockchain

# Initialize blockchain
blockchain = Blockchain()

st.set_page_config(page_title="Supply Chain Tracker", page_icon="📦")
st.title("📦 Blockchain-based Supply Chain Tracker")

# Sidebar: Add a step to blockchain
st.sidebar.header("Add Supply Chain Step")
product_id = st.sidebar.text_input("Product ID")
role = st.sidebar.selectbox("Role", ["Farmer", "Wholesaler", "Distributor", "Retailer", "Customer"])
location = st.sidebar.text_input("Location")
description = st.sidebar.text_area("Description")
add_step = st.sidebar.button("Add Step")

if add_step:
    if product_id and description:
        previous_block = blockchain.get_previous_block()
        previous_proof = previous_block['proof']
        proof = blockchain.proof_of_work(previous_proof)
        previous_hash = blockchain.hash(previous_block)
        data = {
            'product_id': product_id,
            'role': role,
            'location': location,
            'description': description
        }
        block = blockchain.create_block(proof, previous_hash, data)
        st.success(f"Step added to blockchain! Block index: {block['index']}")
    else:
        st.warning("Enter Product ID and Description!")

# Track a product journey
st.header("🔍 Track Product Journey")
search_id = st.text_input("Enter Product ID to Track")
if search_id:
    journey = [block['data'] for block in blockchain.chain if isinstance(block['data'], dict) and block['data'].get('product_id') == search_id]
    if journey:
        for step in journey:
            st.write(f"**Role:** {step['role']}, **Location:** {step['location']}, **Description:** {step['description']}")
    else:
        st.info("No steps found for this Product ID.")

# Display full blockchain
if st.checkbox("Show Full Blockchain Ledger"):
    for block in blockchain.chain:
        st.write(block)

# Validate blockchain
if st.button("Validate Blockchain"):
    if blockchain.is_chain_valid():
        st.success("✅ Blockchain is valid!")
    else:
        st.error("❌ Blockchain has been tampered!")
