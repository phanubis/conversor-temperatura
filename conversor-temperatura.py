import streamlit as st

# configuração da pagina
st.set_page_config(
    page_title = 'Conversor de temperatura',
    page_icon = '🌡️',
    layout = 'centered'
)

# título e descrição
st.title('Conversor de temperatura')
st.markdown('Converta facilmente Celsius, Fahrenheit e Kelvin!')
st.markdown('---')

# entrada da temperatura
temperatura = st.number_input(
    'Digite a temperatura: ',
    min_value = -273.15, # zero absoluto Kelvin
    max_value = 100000.0,
    value = 25.0,

)

# dopdown para selecionar a unidade de origem
unidade_origem = st.selectbox(
    'De: ',
    options = ['Celsius', 'Fahrenheit', 'Kelvin']
)

# dropdown para selecionar a unidade de saida
unidade_saida = st.selectbox(
    'Para: ',
    options = ['Celsius', 'Fahrenheit', 'Kelvin']
)

def converter_temperatura(temp, de, para):
    """Converte temperatura entre Celsius, Fahrenheit e Kelvin"""
    # converter celsius
    
    
    if de == 'Celsius' and para == 'Fahrenheit':
        resultado = (temp * 9/5) + 32  # ✅ Celsius para Fahrenheit
        return resultado

    if de == 'Fahrenheit' and para == 'Celsius':
        resultado = (temp - 32) * 5/9  # ✅ Fahrenheit para Celsius  
        return resultado
    
    if de == 'Celsius' and para == 'Kelvin':
        resultado = (temp + 273.15)  # ✅ Celsius para Fahrenheit
        return resultado

    if de == 'Kelvin' and para == 'Celsius':
        resultado = (temp - 273.15)  # ✅ Fahrenheit para Celsius  
        return resultado    
    
    if de == 'Kelvin' and para == 'Fahrenheit':
        resultado = (temp - 273.15) * 5/9 + 32  # ✅ Celsius para Fahrenheit
        return resultado

    if de == 'Fahrenheit' and para == 'Kelvin':
        resultado = (temp - 32) * 5/9 + 273.15 # ✅ Fahrenheit para Celsius  
        return resultado    
    
# adicionar o botão para mostrar o resultado
st.markdown('---')
if st.button("Converter temperatura", type="primary"):
    # Verifica se não é a mesma unidade
    if unidade_origem == unidade_saida:
        st.warning("Selecione unidades diferentes!")
    else:
        resultado = converter_temperatura(temperatura, unidade_origem, unidade_saida)
        
        # ✅ FORMATAÇÃO IGUAL À ANTERIOR:
        st.success(f"**🎉 Resultado da Conversão:**")
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown(f"""
            <div style='text-align: center; padding: 20px; background-color: #f0f2f6; border-radius: 10px; color:#000'>
                <h3>{temperatura:.2f}° {unidade_origem[0]}</h3>
                <h2>↓</h2>
                <h3 style='color: #ff4b4b;'>{resultado:.2f}° {unidade_saida[0]}</h3>
            </div>
            """, unsafe_allow_html=True)
            
st.markdown("---")
st.markdown(
    '<div style="text-align: center; color: gray;">Feito com ❤️ usando Streamlit</div>', 
    unsafe_allow_html=True
)