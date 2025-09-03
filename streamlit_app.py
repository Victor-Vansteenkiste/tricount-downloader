import streamlit as st
import pandas as pd
import io
import json
from datetime import datetime
from main import TricountAPI, TricountHandler

# Set page config
st.set_page_config(
    page_title="Tricount Transaction Downloader",
    page_icon="💰",
    layout="centered"
)

# Title and description
st.title("💰 Tricount Transaction Downloader")
st.markdown("Enter your Tricount key to download your transaction data as a CSV file.")

# Initialize session state
if 'transactions_data' not in st.session_state:
    st.session_state.transactions_data = None
if 'tricount_title' not in st.session_state:
    st.session_state.tricount_title = None
if 'csv_data' not in st.session_state:
    st.session_state.csv_data = None

# Input field for Tricount key
tricount_key = st.text_input(
    "Tricount Key", 
    placeholder="Enter your Tricount key (e.g., tFrrWPNGNiWjIXZstz)",
    help="You can find this key in your Tricount URL"
)

# Download button
if st.button("🔄 Fetch & Download Transactions", type="primary", disabled=not tricount_key):
    try:
        with st.spinner("Authenticating with Tricount API..."):
            # Initialize API and authenticate
            api = TricountAPI()
            api.authenticate()
        
        with st.spinner("Fetching transaction data..."):
            # Fetch tricount data
            data = api.fetch_tricount_data(tricount_key)
            
            # Parse the data
            handler = TricountHandler()
            tricount_title = handler.get_tricount_title(data)
            memberships, transactions = handler.parse_tricount_data(data)
            
            # Store in session state
            st.session_state.transactions_data = transactions
            st.session_state.tricount_title = tricount_title
        
        with st.spinner("Preparing CSV file..."):
            # Prepare CSV data
            csv_buffer = io.StringIO()
            headers = ["Who Paid", "Total", "Currency", "Description", "When", "Involved", "File Names", "Attachment URLs", "Category"]
            
            # Write headers
            csv_buffer.write(";".join(headers) + "\n")
            
            # Write transaction data
            for transaction in transactions:
                row_data = handler.prepare_transaction_data(transaction)
                # Convert all items to strings and join with semicolon
                csv_line = ";".join(str(item) for item in row_data) + "\n"
                csv_buffer.write(csv_line)
            
            # Store CSV data in session state
            st.session_state.csv_data = csv_buffer.getvalue()
        
        st.success(f"✅ Successfully fetched {len(transactions)} transactions from '{tricount_title}'!")
        
    except Exception as e:
        st.error(f"❌ Error fetching transactions: {str(e)}")
        st.session_state.transactions_data = None
        st.session_state.tricount_title = None
        st.session_state.csv_data = None

# Show download button and preview if data is available
if st.session_state.transactions_data and st.session_state.csv_data:
    # Download button
    st.download_button(
        label="📥 Download CSV",
        data=st.session_state.csv_data,
        file_name=f"Transactions {st.session_state.tricount_title}.csv",
        mime="text/csv",
        type="primary"
    )
    
    # Show summary
    st.subheader("📊 Transaction Summary")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Transactions", len(st.session_state.transactions_data))
    
    with col2:
        total_amount = sum(abs(t['Total']) for t in st.session_state.transactions_data)
        st.metric("Total Amount", f"€{total_amount:.2f}")
    
    with col3:
        unique_payers = len(set(t['Who Paid'] for t in st.session_state.transactions_data))
        st.metric("Unique Payers", unique_payers)
    
    # Show preview of transactions
    st.subheader("🔍 Transaction Preview")
    
    # Create a DataFrame for display
    preview_data = []
    for transaction in st.session_state.transactions_data[:10]:  # Show first 10
        preview_data.append({
            "Who Paid": transaction["Who Paid"],
            "Amount": f"€{transaction['Total']:.2f}",
            "Description": transaction["Description"],
            "Date": datetime.strptime(transaction["When"], "%Y-%m-%d %H:%M:%S.%f").strftime("%Y-%m-%d"),
            "Category": transaction["Category"]
        })
    
    df = pd.DataFrame(preview_data)
    st.dataframe(df, use_container_width=True)
    
    if len(st.session_state.transactions_data) > 10:
        st.info(f"Showing first 10 transactions. Total: {len(st.session_state.transactions_data)} transactions")

# Instructions
with st.expander("ℹ️ How to find your Tricount key"):
    st.markdown("""
    1. Get the tricount url by copying it by sharing the tricount
    2. Look at the URL - it should look like: `https://tricount.com/en/.../{KEY}`
    3. Copy the key part (usually a string of letters and numbers)
    4. Paste it in the input field above
    
    **Example:** If your URL is `https://tricount.com/en/settle/tFrrWPNGNiWjIXZstz`, 
    then your key is `tFrrWPNGNiWjIXZstz`
    """)

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit and the Tricount API")
